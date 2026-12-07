# Email signature

There are two signatures:

- **Full** (`signature.html` / `signature.txt`): logo, contact links and tagline. Use it for clients and replies.
- **Light** (`signature-outreach.html` / `signature-outreach.txt`): name, title, company, phone and website, with no image. Use it for cold outreach. Images and many links push Gmail to file mail under Promotions.

Keep outreach emails to two links at most.

`assets/logo/profile-picture.png` is the square logo used as the sales@ profile picture on its Google account.

- `signature.html`: the HTML version, with the logo. It uses inline styles only, so it works in Gmail, Outlook and Apple Mail. Put it after "Best regards,".
- `signature.txt`: the plain-text version, for the text part of each email.

The logo loads from https://tracesolutionsglobal.com/assets/logo/wordmark.jpg. Keep that file in place.

To add it in Gmail, open `signature.html` in a browser, copy the rendered signature, and paste it into Gmail under Settings, then General, then Signature.

## Sending

Outreach goes out through Resend from `Azaam Dilshan | Trace Solutions Global <sales@tracesolutionsglobal.com>`. The domain is verified in Resend: its records are `resend._domainkey`, `send` and `rsend` in the Hostinger DNS. Replies land in the sales@ iCloud mailbox.
