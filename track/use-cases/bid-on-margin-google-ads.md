---
description: 'Send the profit margin of each order to Google Ads as the conversion value, from your server-side GTM container, without exposing your margins in the page.'
---

# Bid on profit margin in Google Ads with server-side GTM

To bid on profit instead of revenue, send the margin of each order to Google Ads as the conversion value. With Enrichment, your server-side Tag Manager container reads the margin of each product from your data warehouse during the hit, so your margins never appear in the page.

<a href="https://www.quanti.io/contact" class="button primary">Book a demo</a>

## The problem

Value-based bidding in Google Ads optimizes toward the conversion value you send. Most sites send the order revenue, so two orders of the same amount count the same, whatever they earn you.

Sending the margin instead is hard to do from the browser:

* The site usually does not know the margin of a product. It lives in your data warehouse, with your costs.
* Anything written in the page or the data layer can be read by anyone, including your competitors.

## The solution

Your tagging server looks up the margin itself. The site keeps sending the same purchase event, with the items and their quantities. On the server, a variable reads the margin of each item from a copy of your warehouse table and returns the margin of the order.

## What you need

* A tagging server hosted by QUANTI:, with Enrichment enabled. See [Setting up server-side tagging](../../server-side-tagging/setup-guide.md).
* A table or view in your data warehouse with one row per product: the product ID and its margin **per unit**.
* A purchase event whose items carry the same product ID, in `item_id` for a GA4 event.

## Steps

1. **Create a collection.** In the **Enrichment** tab of your server, create a collection from your product table. Name it, `products` in this example, with the product ID as the key and `margin` as a field.
2. **Import the variable template.** Download the template from the **Enrichment** tab and import it in the **Templates** of your server container.
3. **Create the variable.** Create a variable named **Order margin** from the **QUANTI: Enrichment Lookup** template:
   * **Collection**: `products`
   * **Returns**: *A field summed over the items*
   * **Field to sum**: `margin`
   * **When an item is not in the collection**: *Return nothing*
4. **Use it in your tag.** In your Google Ads conversion tag, set the conversion value to `{{Order margin}}`.

The variable multiplies the margin of each item by its quantity, then adds everything up.

Every parameter is described in [Enrichment](../../server-side-tagging/enrichment.md).

## What to watch for

**Keep *Return nothing* when a product is missing.** With *Count it as 0*, an order holding a product that is not in the collection is reported with a lower value than the real one, and nothing tells you.

**Store the margin per unit.** The variable multiplies the field by the quantity of each item. A margin already multiplied by a quantity would be counted twice.

**One row per product.** If your table holds several rows for the same product, a price history for example, only one of them is kept and you cannot choose which. The refresh reports no error. Use a view that keeps the latest row of each product.

**The collection name must match exactly.** A name that differs by one character reads an empty collection, and the variable returns nothing.

**Margins are refreshed once a day.** A margin changed in your warehouse today is used from the next refresh.

## Where your margins are

The collection is copied to your tagging server and read there during the hit. The variable calls an address that only exists inside the server and cannot be reached from the Internet. Nothing is added to the page or to the data layer.

## Go further

* [Enrichment](../../server-side-tagging/enrichment.md): the three kinds of variable, customer data and consent, limits.
* [Field reference](../../server-side-tagging/field-reference.md)

<a href="https://www.quanti.io/contact" class="button primary">Book a demo</a>
