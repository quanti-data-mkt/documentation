---
description: 'Enrich your server-side events with data from your warehouse, during the hit.'
---

# Enrichment

Enrichment lets your tags read data from your data warehouse while a hit is being
processed: the margin and stock of a product, the segment of a customer, any field
your site does not know or should not expose.

The records are kept on your tagging server itself. A variable in your Tag Manager
server container reads them during the hit, and your tags use the result like any
other variable.

Enrichment is an option of a server hosted by QUANTI:. It is enabled server by
server, from the **Enrichment** tab.

## What it is for

**Bid on profit, not on revenue.** Send the order margin as the conversion value
to your ad platforms, without ever publishing your margins in the page.

**Complete your ecommerce events.** Add fields to each item of an event: margin,
stock status, category, brand, anything your warehouse holds per product.

**Add what you know about a customer.** Read one record by its key, for example
the segment of a logged-in user from the user ID sent by the site.

## How it works

1. You declare **collections**. A collection is a table or view of your data
   warehouse, with one record per key: you pick the source, its key column and the
   fields your tags need.
2. QUANTI: copies each collection to your server and refreshes it every day.
3. In your server container, the **QUANTI: Enrichment Lookup** variable reads the
   records during the hit.

The records never leave your server at read time: the variable calls an address
that only exists inside the server and cannot be reached from the Internet.

## Setting it up

1. Open your server in QUANTI:, then the **Enrichment** tab, and enable the option.
2. Click **Create a collection**. It opens the connector page of your server's
   enrichment, where each collection is created and mapped in the **Mapping**
   tab, like any reverse connector: choose the source table or view, the key
   column, and the fields to add.
3. Name the collection. There are no predefined names: the name is the one you
   give it here, in lowercase letters, digits and underscores, 32 characters at
   most. `products` and `users` in this page are only examples. The name is what
   you will type in Tag Manager, and it cannot be changed after the first
   refresh.
4. Back in the **Enrichment** tab, download the variable template. The downloaded
   file lists the collections of your server and their fields in the help of the
   **Collection** parameter.
5. In your server container, open **Templates**, create a new variable template,
   then use the ⋮ menu and **Import** to load the file.
6. Create one variable per need (see below), then use it in your tags.

{% hint style="info" %}
A server created before enrichment existed shows a message asking you to contact
QUANTI: support. We install enrichment on it with no change to its address or its
DNS records. Do not delete and recreate the server.
{% endhint %}

## The three kinds of variable

The **Returns** parameter of the variable sets what it gives back.

### The event items, enriched

Returns the `items` of an ecommerce event with the fields of the collection added
to each item.

| Parameter | What to enter |
|---|---|
| Collection | The collection name, exactly as shown in the Enrichment tab. |
| Items in event data | Where the items are in the event. `items` for a GA4 event. |
| Item key | The item property that matches the key of the collection. `item_id` by default. |
| Fields to add | The fields to copy, separated by commas. Empty copies all of them. |
| Prefix for added fields | Optional. Added in front of each field name. |
| Overwrite fields the item already has | Off by default, so that a value sent by the site (a promotional price, for example) is never replaced. |

An item that is not in the collection is returned unchanged.

### A field summed over the items

Returns one number: the chosen field multiplied by the quantity of each item, then
added up. Typical use: the margin of an order.

| Parameter | What to enter |
|---|---|
| Field to sum | The field of the collection, for example `margin`. |
| When an item is not in the collection | **Return nothing** (default) or **Count it as 0**. |

Keep **Return nothing** for a conversion value. With **Count it as 0**, an order
holding a product missing from the collection is reported with a lower value than
the real one, and nothing tells you.

### One record

Returns the record matching a key, or a single field of it.

| Parameter | What to enter |
|---|---|
| Key | Usually a variable, for example the user ID sent by the site. |
| Field | The field to return. Empty returns the whole record. |
| Output | **As stored** (default), or a SHA-256 hash with Google or Meta normalization, for an email or a phone number. |
| Only return the record when ad_user_data consent is granted | On by default. |
| ad_user_data consent | A variable holding the visitor's consent for this hit. |

## Example: bidding on margin with Google Ads

1. Create a collection, named `products` here, with the key `item_id` and the
   field `margin`.
2. Create a variable **Order margin**: Returns *A field summed over the items*,
   Field to sum `margin`, When an item is not in the collection *Return nothing*.
3. In your Google Ads conversion tag, set the conversion value to
   `{{Order margin}}`.

## Customer data and consent

Customer fields are stored as they are in your data warehouse, not hashed. Two
ad platforms do not normalize an email the same way before hashing it, and only
the tag knows where the data is going.

In return:

* **Nothing is written to the disk of the server.** Records are kept in memory
  only. If the server restarts, the collections are sent again in full,
  automatically.
* **The variable checks consent.** For a collection holding customer data, leave
  *Only return the record when ad_user_data consent is granted* on. Consent counts
  as granted when the variable you provide is `granted`, `true`, `1` or true.
  Anything else, or an empty value, counts as refused: the variable returns
  nothing and the hit goes out unenriched.
* **Hash only when the tag expects a hash.** Most Google and Meta server tags
  hash user data themselves: keep **As stored** for them. For a hashed output, the
  country code must already be in the phone number.

## What to know before you rely on it

**One record per key.** If the source holds several rows for the same key (a
history table, for example), only one of them is kept and you cannot choose
which. The refresh reports no error. For a history table, use a view that keeps
the latest row of each key.

**A failed lookup never breaks a hit.** If the records cannot be read, the variable returns the items
unchanged, or nothing. Your tags still fire; they are only missing the added
data.

**A template is frozen when you import it.** A collection created afterwards
works, but it is not listed in the help of the variable. Download the template
again to refresh the list.

**The Collection name must match exactly.** A name that differs by one character
reads an empty collection, and the variable returns nothing.

## Limits

| | |
|---|---|
| Records per server | 1 million |
| Fields added per collection | 30 |
| Key length | 128 characters |
| Record size | 8 KB |
| Keys read per hit | 100 |
| Refresh | Every day, all the collections of a server together |

The **Enrichment** tab shows the number of records and the memory used, read
every five minutes.

## Turning it off

Turning enrichment off deletes the records from your server. Your variables then return nothing and
your tags go out unenriched, without error.
