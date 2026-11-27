# Lace Dia Shop starter

## Included
- `index.html`: responsive Aesthetic Premium storefront mockup.
- `bot.py`: Telegram bot starter for collecting order requests (not connected to a supplier).
- `.env.example`: configuration placeholders.
- `requirements.txt`: Python dependency.

## Important before going live
1. Confirm the exact domain is `lacediashop.com` (Lace + Dia + Shop, no spaces) and check availability at the registrar. No domain has been purchased by this package.
2. Register `@LaceDiaShopBot` in Telegram's official `@BotFather`; username availability is not guaranteed.
3. Obtain written supplier confirmation and API docs for all four products: Starlight Normal, Starlight Premium, Diamonds, Weekly Pass.
4. Configure a real backend, database, HTTPS hosting, order status handling, supplier API credentials, and admin access.
5. A KBZPay QR screenshot/static QR alone does not verify payment automatically. For safe launch, show the merchant QR and require admin verification, or obtain an authorized payment gateway/merchant API. Never auto-deliver based only on a customer-uploaded screenshot.
6. Never ask customers for their Moonton password, Telegram login code, or OTP.

## Run the website demo
Open `index.html` in a browser. The form is a visual demo only; it does not submit to a server, accept payment, or deliver products.

## Run the Telegram bot starter
- Create a bot with Telegram `@BotFather`.
- Copy `.env.example` to `.env` and fill in `BOT_TOKEN` and `ADMIN_CHAT_ID`.
- Install: `pip install -r requirements.txt`
- Run: `python bot.py`

The bot starter only collects order details and forwards them to an admin for manual handling. It deliberately does not claim payment verification or supplier fulfillment. Supplier integration should be added only after receiving official API documentation.
