## Composer and conversation checks

| Decision | What to hand off |
|---|---|
| Can this run as an ordinary post? | Use the final text, not a count of bytes or visible glyphs. Counting Characters documents weighted Unicode and shortened links. Paste the actual link and preview. If it doesn't fit, remove repetition, use a connected post for a different point, or choose a supported longer format; don't drop the scope of a result. |
| Should it be a thread? | X Help, How to create a thread on X, describes connecting posts from one person. House test: read the root and each continuation separately. Identify the object, change or question in each. Preview the order and attached media. |
| Does a screenshot carry the evidence? | X Help, How to write great image descriptions, asks for relevant context and meaningful image text. The image description field allows 1,000 characters. Explain the observation and put a long source document in the post destination, not in the image description. |
| Is the post commercial? | In Content Disclosure settings select Paid Partnership when X's Paid Partnerships Policy covers the arrangement. Check prohibited categories and market exceptions. A quoted customer, gifted sample and commission are different relationships: identify the actual one. |
| Was media synthesized or edited? | Preserve what was changed and don't use the asset as an unaltered record. Check the current Authenticity policy, market and disclosure control; a text-writing aid isn't evidence that the depicted event was fabricated. |
| Is a tool posting on the author's behalf? | X's Automation rules distinguish an automated action from a human composing a post. Check the proposed action under those rules (especially unsolicited replies, mentions and DMs), the operator's permission and the current API entitlement. A thread draft is not consent to send it. |

House checks for other surfaces: for an Article, Space, poll, community post or longer video, confirm the actual account, editor, audience, permissions and accepted asset. Draft the feed invitation or caption here; don't write a long-form article as a fallback. A billing plan, help-page example or source-code scoring parameter isn't a promise about this account's reach, access or costs.

For an authorized integration, X Developer Docs, Create or Edit Post, distinguishes a reply's `reply.in_reply_to_tweet_id` from a quote's `quote_tweet_id` on `POST /2/tweets`; uploaded media references belong in `media.media_ids`. Hand off the original post identifier and intended operation rather than converting a quote into a reply by accident. Check the connector's permissions and preview against the current account; these field names don't grant permission.
