## Choose the surface and preview what will actually appear

Meta's New Ways to Create Content on Instagram describes separate creation tools for photos, carousels, Stories and Reels. In a carousel, use a first frame that identifies the object and order the remaining evidence so a reader can inspect the comparison. In a Reel, put labels where the interface won't obscure them. In a Story, test the actual sticker, text contrast and frame duration. These are house design checks, not placement or recommendation rules.

Meta's Reels Insights announcement, New Features on Instagram Reels, distinguishes total watch time (including replays) from average watch time. Record the actual field name and denominator in the account before comparing. Time watched says nothing by itself about whether someone understood, bought or shared. Meta's Trial Reels announcement describes showing trials to non-followers first; confirm whether sharing to followers is manual or automatic before promising a test.

Meta's approach to labeling AI-generated content describes labels from technical signals or self-disclosure. Record generated or meaningfully edited assets for review; don't substitute a synthetic product result for source footage. Check the applicable disclosure control in the native app or the chosen publishing integration. Verify audio rights for the planned commercial use rather than treating an available soundtrack as a license.

## API contract for a scheduler handoff

Meta's Instagram Platform Content Publishing documentation describes account-scoped media containers, a separate publish operation and a publishing-limit query. These are integration contracts, not instructions to publish a draft or guarantees about a particular connector.

| Need | Hand off |
|---|---|
| Identify the asset and operation | Account, media type, caption, approved asset locator and intended surface. A container from `/<IG_ID>/media` is not a published post. The publisher can check `/<IG_CONTAINER_ID>?fields=status_code`; publication uses `/<IG_ID>/media_publish` with the creation ID. |
| Check account limits | Use `/<IG_ID>/content_publishing_limit` and the endpoint for the selected media type rather than copying a native composer limit into a scheduler brief. |
| Provide alt text | The image container supports `alt_text`; don't promise the same field for Reels or Stories. Supply captions and descriptions with the asset. |
| Self-disclose generated media | When applicable, indicate `is_ai_generated=true` on the container; for a carousel the flag goes on the carousel container, not its children. If the connector can't carry the disclosure, mark native review required. |
| Trial Reel | If supported, `trial_params.graduation_strategy` distinguishes `MANUAL` from `SS_PERFORMANCE`. Record the owner's choice; don't silently opt in to broader sharing. |

For a partnership via an integration, check whether the selected API version, account and connector expose `branded_content_sponsor_ids` or `is_paid_partnership`. The Publishing guide documents these as container parameters; don't substitute an ordinary mention for a required partnership label.
