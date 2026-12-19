## Native preview and API handoff

Bluesky's Posts in-depth shows how text, reply references, images, quotes and external cards differ. The current app.bsky Lexicons are the API contract. A schema ceiling isn't evidence that the account's composer or scheduler supports a feature.

| Object | What the distinction changes |
|---|---|
| app.bsky.feed.post | Text is capped at 300 grapheme clusters. Mentions, links and tags are rich-text facets, not separate paragraphs to omit when checking the rendered text. Preview the final post. |
| Reply or quote | A reply identifies its root and parent; a quote embeds a reference to the quoted record. For a thread, give the publisher the intended order and exact parent. For a quote, verify which record is being cited. |
| app.bsky.embed.images vs app.bsky.embed.gallery | The images record allows four images. The gallery lexicon documents a client authoring soft limit of ten items and a higher schema ceiling. Don't tell someone that four is a universal composer cap, or that the schema ceiling can be posted by their client. Supply relevant alt text for each image. |
| app.bsky.embed.video | The record supports captions; prepare the relevant language and accurate caption file. Check accepted duration, size and combination of media in the intended client; don't confuse blob size with runtime or feed eligibility. |
| app.bsky.feed.threadgate | The record distinguishes no allow-list field (anyone can reply) from an empty list (no one can). Confirm the author wants the chosen setting. A reply gate doesn't establish quote or recommendation settings. |
| app.bsky.actor.contentVisibilityDeclaration | Treat this as a discovery preference, not a privacy guarantee. Preview profile, audience, reply and quote controls separately. |

House handoff: include the account, destination or record identifier, ordered assets, descriptions, captions, disclosure and any unverified controls. For a bot or scheduler, check the specific provider's authentication, limits and policy before authorizing any interaction. Bluesky Community Guidelines prohibit spam, deceptive identities and manipulation; receiving a mention isn't blanket consent to contact other users.

For a visibility handoff the preference field is `hideFromAlgorithmicRecommendations`; absence is treated as false in the lexicon. Don't describe it as making the account private or erasing a shared post.
