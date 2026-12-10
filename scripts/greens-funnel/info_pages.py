"""All American Greens information and policy pages for shop.sixpackabs.com.

Used only by build_live.py. Produces five clean pages styled in the locked
All American Greens Design F palette (deep green, restrained gold, warm cream, Archivo):
  - questions  (/pages/greens-questions)
  - contact    (/pages/greens-contact)   -- uses Shopify native {% form 'contact' %}
  - shipping   (/pages/greens-shipping-and-returns)
  - privacy    (/pages/greens-privacy-policy)
  - terms      (/pages/greens-terms)
"""

SUPPORT = 'support@sixpackabs.com'


def info_pages(links):
    L = links
    pages = {}

    pages['questions'] = (
        'Questions',
        f'''<main class="info-main" data-info="questions"><div class="info-col">
<h1>Questions About All American Greens</h1>
<hr class="info-rule">
<p class="info-lead">Here are straightforward answers to the most common questions about All American Greens, how to use it, and how your order works.</p>

<h2>1. How do I take All American Greens, and how long will it take to notice a difference?</h2>
<p>Mix 1 scoop into 8 to 12 ounces of cold water, stir or shake until dissolved, and drink. Most people take it first thing in the morning or right before a mid-afternoon slump.</p>
<p>On day one, you will notice the crisp watermelon taste with no grassy aftertaste. Within the first couple of weeks of daily use, many people notice smoother digestion, less bloating, and steadier afternoon energy. As with any daily habit, the strongest payoff builds with 60 to 90 days of steady use.</p>

<h2>2. What is inside each scoop?</h2>
<p>Every 11.4 g scoop delivers 6,000 mg of organic wheatgrass powder and 1,000 mg of organic spirulina (7,000 mg of core organic greens total), backed by 29 additional superfood greens, superfruits, natural plant fibers, and the probiotic Lactobacillus acidophilus. Every ingredient and milligram amount is printed openly on the Supplement Facts label with zero proprietary blends.</p>

<h2>3. What about sugar and allergens?</h2>
<p>All American Greens has zero added sugar and is lightly sweetened with natural stevia leaf extract. Because the first ingredient is 6,000 mg of organic wheatgrass leaf powder, the Supplement Facts label carries a "Contains: Wheat" notice. If you have a wheat allergy, a medical condition, or take any medication, speak with your doctor before adding any new supplement to your routine.</p>

<h2>4. How does the Free First Month offer work?</h2>
<div class="info-box">
<ul>
<li>Your first full 30-serving tub of All American Greens is free. You pay only $9.99 shipping today.</li>
<li>You are enrolled in Monthly Delivery. About 30 days after your order, and every 30 days after that, we ship a fresh tub and bill your card $67, shipping included (31% off the regular $97 price), until you cancel.</li>
<li>We email you a reminder at least 7 days before your first $67 charge.</li>
<li>You can cancel, skip a month, or update your card anytime from your account link in your confirmation email, or by emailing <a href="mailto:{SUPPORT}">{SUPPORT}</a>.</li>
<li>If you cancel before your first $67 charge, you keep your free tub and will not be billed again.</li>
</ul>
</div>

<h2>5. Can I buy just one tub with no monthly shipments?</h2>
<p>Yes. On the <a href="{L['order']}">order page</a>, you can choose "One tub, one time" for $97 with free shipping and no recurring shipments.</p>

<h2>6. How does the 1-year money-back guarantee work?</h2>
<p>Return any unopened tubs within one full year of receiving your shipment for a 100% refund of the product price paid for those tubs. See our <a href="{L['shipping']}">Shipping and Returns page</a> for simple return steps.</p>

<h2>7. Where is All American Greens made?</h2>
<p>All American Greens is made in the USA in an FDA-registered, GMP-certified facility.</p>

<h2>8. Still have a question?</h2>
<p>Email <a href="mailto:{SUPPORT}">{SUPPORT}</a> or send a message on our <a href="{L['contact']}">Contact page</a>. We reply within 1 to 2 business days.</p>
</div></main>'''
    )

    pages['contact'] = (
        'Contact Us',
        f'''<main class="info-main" data-info="contact"><div class="info-col">
<h1>Contact Us</h1>
<hr class="info-rule">
<p>Customer support for All American Greens and SixPackAbs.com is provided by Rose Digital Holdings LLC. We answer every message within 1 to 2 business days.</p>

<h2>How To Reach Us</h2>
<ul>
<li>Email: <a href="mailto:{SUPPORT}">{SUPPORT}</a></li>
<li>Hours: Monday to Friday, 9:00 AM to 5:00 PM Central Time, except US federal holidays</li>
<li>Mailing address: Rose Digital Holdings LLC, 3520 Cavu Rd, Georgetown, Texas 78628, United States</li>
</ul>

<h2>Send Us A Message</h2>
<form class="info-form" id="ContactForm">
<div class="info-field"><label for="cf-name">Name</label><input id="cf-name" name="Name" type="text" autocomplete="name" required></div>
<div class="info-field"><label for="cf-email">Email</label><input id="cf-email" name="Email" type="email" autocomplete="email" required></div>
<div class="info-field"><label for="cf-order-number">Order number <span>(optional)</span></label><input id="cf-order-number" name="Order number" type="text" autocomplete="off"></div>
<div class="info-field"><label for="cf-topic">Topic</label><select id="cf-topic" name="Topic"><option value="">Choose a topic</option><option>Order or shipping</option><option>Cancel or change my monthly delivery</option><option>Returns and refunds</option><option>Product and label questions</option><option>Privacy request</option></select></div>
<div class="info-field"><label for="cf-message">Message</label><textarea id="cf-message" name="Message" rows="6" required></textarea></div>
<button type="submit" class="info-send">Send Message</button>
<p class="info-formline">We reply within 1 to 2 business days.</p>
</form>
<p>Please include your order number if you have one. Do not send payment card numbers by email or through this form.</p>

<h2>Common Requests</h2>
<h3>Cancel or change monthly delivery</h3>
<p>You can cancel, skip a month, or update your card anytime from the account link in your confirmation email. You can also email us or use the form above, and we will confirm the change by email. Contact us before your next order date to avoid the next charge.</p>
<h3>Returns and refunds</h3>
<p>Send us your order number and we will reply with return instructions. Unopened tubs can be returned within one year of receiving them for a full refund of the price you paid for those tubs.</p>
<h3>Order status</h3>
<p>Your live tracking link is in the shipping confirmation email we send when your order leaves our warehouse. If you cannot find it, send us the email address you ordered with and we will look it up.</p>
<h3>Privacy requests</h3>
<p>To ask what personal information we hold about you, or to have it corrected or deleted, email us with the subject line Privacy Request. See our <a href="{L['privacy']}">Privacy Policy</a> for details.</p>
<h3>Product safety</h3>
<p>If you believe you have had a serious reaction to one of our products, stop using it and contact your doctor. Then please tell us using the email or mailing address above so we can record and report it as required.</p>
</div></main>'''
    )

    pages['shipping'] = (
        'Shipping and Returns',
        f'''<main class="info-main" data-info="shipping"><div class="info-col">
<h1>Shipping and Returns</h1>
<hr class="info-rule">
<h2>Shipping</h2>
<h3>Where we ship</h3>
<p>We ship to addresses within the United States.</p>
<h3>Shipping costs</h3>
<ul>
<li>Free First Month offer: $9.99 shipping and handling on your first tub.</li>
<li>Monthly deliveries: shipping is included in the $67 monthly price.</li>
<li>One-time orders ($97) and post-order upgrades: $0 extra shipping charge.</li>
</ul>
<p>Your exact shipping cost is always shown on the order page before you pay.</p>
<h3>When your order ships</h3>
<p>Orders are prepared at our US fulfillment center and typically ship within 2 to 5 business days. Most US orders arrive within 5 to 10 business days from your order date. You receive a confirmation email right after ordering and a shipping confirmation email with your live tracking link when your package leaves the warehouse.</p>
<h3>Changing your address</h3>
<p>To change the shipping address on an order, contact us as soon as possible at <a href="mailto:{SUPPORT}">{SUPPORT}</a>. We can update it if your order has not shipped yet.</p>
<h3>Damaged, missing, or lost orders</h3>
<p>If your order arrives damaged, an item is missing, or tracking shows it has not arrived, email us with your order number. We will replace the item or refund it at no cost to you.</p>

<h2>Returns And Refunds</h2>
<h3>One-year money-back guarantee</h3>
<p>If you are not satisfied with All American Greens, you can return any unopened tubs within one full year of receiving them for a 100% refund of the product price you paid for those tubs.</p>
<h3>How to return an order</h3>
<p class="info-step"><b>Step 1.</b> Email <a href="mailto:{SUPPORT}">{SUPPORT}</a> or use the form on our <a href="{L['contact']}">Contact page</a>. Include your order number.</p>
<p class="info-step"><b>Step 2.</b> We reply within 1 to 2 business days with the return address and instructions.</p>
<p class="info-step"><b>Step 3.</b> Send back the unopened tubs using a shipping service with tracking.</p>
<p class="info-step"><b>Step 4.</b> We refund your original payment method, usually within 10 business days after we receive your return, and email you a confirmation.</p>
<h3>Return shipping and original shipping charges</h3>
<p>You pay the cost of sending a return back to us, and original shipping charges are not refunded. If the return is due to our mistake, such as a damaged or wrong item, we pay for the return and refund everything.</p>
<h3>Your free first tub</h3>
<p>The first tub in the Free First Month offer is free, so there is no product charge to refund. It is yours to keep whether or not you continue.</p>

<h2>Canceling Monthly Delivery</h2>
<p>You can cancel monthly delivery at any time from your account page link or by emailing <a href="mailto:{SUPPORT}">{SUPPORT}</a>. Cancel before your next billing date to stop future shipments and charges. Any order already charged will still ship and is covered by our one-year money-back guarantee on unopened tubs.</p>
</div></main>'''
    )

    pages['privacy'] = (
        'Privacy Policy',
        f'''<main class="info-main" data-info="privacy"><div class="info-col">
<h1>Privacy Policy</h1>
<hr class="info-rule">
<p class="info-date">Effective date: December 9, 2026</p>
<p>This Privacy Policy explains what personal information Rose Digital Holdings LLC ("we", "us") collects through SixPackAbs.com and its shop and checkout pages, how we use it, who we share it with, and the choices you have. By using this website you agree to this policy.</p>

<h2>1. Who We Are</h2>
<p>SixPackAbs.com is owned and operated by Rose Digital Holdings LLC, 3520 Cavu Rd, Georgetown, Texas 78628, United States. For any privacy question or request, email <a href="mailto:{SUPPORT}">{SUPPORT}</a> with the subject line Privacy Request, or write to the mailing address on our <a href="{L['contact']}">Contact page</a>.</p>

<h2>2. Information We Collect</h2>
<h3>Information you give us</h3>
<ul>
<li>Contact and delivery details: your name, email address, shipping address, billing address, and phone number.</li>
<li>Order details: the products you order, your monthly delivery settings, and your order history.</li>
<li>Payment details: your payment is handled by our payment processor (Stripe) through encrypted checkout fields. We receive confirmation of payment and the last four digits and brand of your card. We do not receive or store your full card number.</li>
<li>Messages: anything you send us by email or through our contact form.</li>
</ul>
<h3>Information collected automatically</h3>
<ul>
<li>Device and usage data: your IP address, browser and device type, pages viewed, buttons clicked, video watch progress, and referring campaign parameters.</li>
<li>Cookies and similar technologies: small files and tags that remember your settings, measure how the website is used, and measure advertising performance.</li>
</ul>
<h3>Information from other sources</h3>
<ul>
<li>Our shop platform, payment processor, and shipping carriers send us order, payment, and delivery status.</li>
<li>Advertising platforms send us summary reports about how our ads perform.</li>
</ul>

<h2>3. How We Use Information</h2>
<ul>
<li>To process, ship, and support your orders, including monthly deliveries, billing reminders, returns, and refunds.</li>
<li>To answer your questions and requests.</li>
<li>To send transactional order, shipping, and account emails.</li>
<li>To send marketing emails or SMS updates only if you have requested them. You can opt out at any time.</li>
<li>To measure and improve our website, products, and advertising.</li>
<li>To prevent fraud, keep the website secure, and meet legal obligations.</li>
</ul>

<h2>4. Health-Related Information</h2>
<p>We do not ask for medical records. We do not use quiz answers or health information to target advertising to you, and we do not send that information to advertising platforms.</p>

<h2>5. Cookies, Analytics And Advertising</h2>
<p>We and our service providers use cookies, pixels, and tags for three purposes: necessary site and checkout operation, site analytics, and measuring advertising performance (including Google Ads and YouTube).</p>
<p>Your choices:</p>
<ul>
<li>Turn off personalized ads from Google at <a href="https://adssettings.google.com" rel="noopener">https://adssettings.google.com</a>.</li>
<li>Opt out of personalized ads at <a href="https://optout.aboutads.info" rel="noopener">https://optout.aboutads.info</a> and <a href="https://optout.networkadvertising.org" rel="noopener">https://optout.networkadvertising.org</a>.</li>
<li>Block or delete cookies in your browser settings. Necessary cookies are required for checkout to work.</li>
<li>Where required by law, we honor Global Privacy Control signals from your browser as an opt-out of targeted advertising.</li>
</ul>
<p>To learn how Google uses information from sites that use its services, see <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">https://policies.google.com/technologies/partner-sites</a>.</p>

<h2>6. How We Share Information</h2>
<p>We share personal information only with service providers working for us (our shop platform, Stripe payment processing, fulfillment partner and shipping carriers, email and customer support tools, analytics providers, and advertising measurement partners), with authorities when required by law, or with a buyer or successor if our business is sold or merged. We do not sell your personal information for money.</p>

<h2>7. How Long We Keep Information</h2>
<p>We keep order and billing records as long as needed to provide our services, honor our guarantee, handle disputes, and meet tax and legal obligations.</p>

<h2>8. How We Protect Information</h2>
<p>Every page on this site uses HTTPS encryption. Card payments are processed directly by PCI-DSS compliant Stripe Elements so full card numbers never touch our servers.</p>

<h2>9. Your Rights And Choices</h2>
<p>Depending on your state, you may have the right to know what personal information we hold about you, request a copy, ask us to correct or delete it, or opt out of targeted advertising. Email <a href="mailto:{SUPPORT}">{SUPPORT}</a> with the subject line Privacy Request. We will confirm your identity using the email address on your order and respond within 45 days.</p>

<h2>10. Children</h2>
<p>This website and our products are intended for adults aged 18 and over. We do not knowingly collect personal information from anyone under 18.</p>

<h2>11. Where Information Is Processed</h2>
<p>We sell and ship within the United States, and your information is processed and stored in the United States.</p>

<h2>12. Changes To This Policy</h2>
<p>If we change this policy, we will post the updated version on this page and update the effective date above.</p>

<h2>13. Contact Us</h2>
<p>Rose Digital Holdings LLC, 3520 Cavu Rd, Georgetown, Texas 78628, United States. Email: <a href="mailto:{SUPPORT}">{SUPPORT}</a>.</p>
</div></main>'''
    )

    pages['terms'] = (
        'Terms and Conditions',
        f'''<main class="info-main" data-info="terms"><div class="info-col">
<h1>Terms and Conditions</h1>
<hr class="info-rule">
<p class="info-date">Last updated: December 9, 2026</p>
<p>These Terms and Conditions ("Terms") are an agreement between you and Rose Digital Holdings LLC ("we", "us"), the owner and operator of SixPackAbs.com. They apply to your use of this website and to every order you place. By using this website or placing an order, you agree to these Terms.</p>

<h2>1. Who Can Order</h2>
<p>You must be at least 18 years old and have a shipping address in the United States to place an order. You must be the owner of the payment method you use, or have the owner's permission to use it.</p>

<h2>2. Our Products</h2>
<p>We sell dietary supplements. We describe each product as accurately as possible and list its ingredients clearly. Packaging and formulas can change over time; the Supplement Facts label on the container you receive is the final word on what it contains and how to use it.</p>

<h2>3. Health Information</h2>
<p>Nothing on this website is medical advice. Our products are not intended to diagnose, treat, cure, or prevent any disease. Talk to your doctor before using any supplement, especially if you have a medical condition, have allergies (All American Greens contains wheat from organic wheatgrass leaf powder), or take any medication. Individual results vary.</p>

<h2>4. Prices And Payment</h2>
<p>All prices are in US dollars. The full amount you pay today, including shipping and any applicable sales tax, is shown before payment. Charges appear on your credit card or bank statement as "SIXPACKABS.COM". We may refuse or cancel an order if a price was displayed in error or we suspect fraud, in which case any payment collected is refunded in full.</p>

<h2>5. The Free First Month Offer And Monthly Delivery</h2>
<p>This section applies if you select the Free Month's Supply option for All American Greens.</p>
<div class="info-box">
<ul>
<li>Your first full 30-serving tub of All American Greens is free. You pay $9.99 shipping and handling plus any applicable tax today.</li>
<li>By selecting this offer, you enroll in Monthly Delivery.</li>
<li>About 30 days after your initial order, and every 30 days after that, we ship a fresh tub and charge your payment method $67 plus any applicable tax, shipping included, until you cancel.</li>
<li>If you accept a prepaid All American Greens pack on the post-order upgrade page and leave the "Keep my monthly $67 shipments on top of this package" box unchecked, your monthly subscription is automatically canceled so there are no recurring monthly charges.</li>
<li>We email you a reminder at least 7 days before your first $67 charge.</li>
<li>You can cancel, skip a month, or update your card anytime online from your account page or by emailing <a href="mailto:{SUPPORT}">{SUPPORT}</a>. Cancel before your next billing date to avoid the next charge.</li>
<li>If you cancel before the first $67 charge, you keep your free tub and are not billed again.</li>
<li>The Free First Month offer is limited to one per customer and one per household.</li>
</ul>
</div>

<h2>6. Shipping</h2>
<p>Shipping destinations, costs, and timelines are described on our <a href="{L['shipping']}">Shipping and Returns page</a>, which is part of these Terms.</p>

<h2>7. Returns And Refunds</h2>
<p>All American Greens is backed by a one-year money-back guarantee on unopened tubs. Full return steps are on our <a href="{L['shipping']}">Shipping and Returns page</a>.</p>

<h2>8. Use Of This Website</h2>
<p>You agree not to use this website for anything unlawful, interfere with its operation, or copy its content by automated means. Products are sold for personal use and not for resale.</p>

<h2>9. Intellectual Property</h2>
<p>Text, images, videos, logos, and other content on this website belong to Rose Digital Holdings LLC or its licensors and may not be copied or republished without written permission.</p>

<h2>10. Reviews And Personal Stories</h2>
<p>Any review or personal story describes one person's experience, is not typical, and is not a guarantee of specific results.</p>

<h2>11. Disclaimer Of Warranties And Limit Of Liability</h2>
<p>Except for our money-back guarantee and rights that cannot be limited by law, this website and our products are provided "as is". To the extent allowed by law, our total liability for any claim related to an order is limited to the amount you paid for that order.</p>

<h2>12. Governing Law And Disputes</h2>
<p>These Terms are governed by the laws of the State of Texas. Please contact us first with any concern so we can work to resolve it within 30 days. Any unresolved dispute will be brought in state or federal courts located in Williamson County, Texas.</p>

<h2>13. Privacy</h2>
<p>Our <a href="{L['privacy']}">Privacy Policy</a> explains how we collect and use personal information and is part of these Terms.</p>

<h2>14. Contact</h2>
<p>Rose Digital Holdings LLC, 3520 Cavu Rd, Georgetown, Texas 78628, United States. Email: <a href="mailto:{SUPPORT}">{SUPPORT}</a>.</p>
</div></main>'''
    )

    return pages
