# RA-31 Great Again T S04 paid ad setup

December 3, 2026. Dan approved the pointing cover adapted from the Great Again T S03 thumbnail. He approved the complete 36.27-second vertical video on December 2. [Approved thumbnail review](http://127.0.0.1:10482/)

## Master and private backup

All three Drive downloads matched the local files byte for byte by SHA-256. Drive returned separate owner-only permission records for each file and the folder. [Private backup folder](https://drive.google.com/drive/folders/1p1beKRsEV1638wUXsW0aC91SVhgjjPQX)

| File | Bytes | SHA-256 |
|---|---:|---|
| [Approved MP4](https://drive.google.com/file/d/1dsOqQ1ojIPE3Y0ZAzZ7A6wQn5C4L3fVw/view) | 28,650,416 | `263f48039ca452d193a241edc854ed6b182eae2d258d4dd0128fb62f6d4963f6` |
| [English SRT](https://drive.google.com/file/d/1NDg7fnVsojDqGJQZ4_oJpu2ssopm-RHS/view) | 1,452 | `93d3a353fc2d9d0b21b9bf9d4a71098f8c20079005351b1c264f158b01fc768f` |
| [Approved pointing cover](https://drive.google.com/file/d/1PcOaZnHywlDdtNeHa51Z4bpq7Q_f4E4e/view) | 613,299 | `6cecfc712ab286299733930c0f2bc8f089b2c2f96c5fdb5e3cd43f1979d85adf` |

## Unlisted YouTube

- Uploaded the exact 1080 × 1920 master under category 26. Readback confirmed Daniel Rose channel `UC236gjadarHAhEhOMYNGJ9g`, Unlisted, HD, processing succeeded, embeddable, and not made for kids. oEmbed returned the same title and author. The approved voice measures −14.3 LUFS and −2.0 dBTP. [Unlisted video](https://youtu.be/yaDjDlwcYlI)
- Submitted AI use as No for the filmed dialogue and gestures, aesthetic kitchen backdrop and graphic overlays. Thumbnail generation alone is exempt from YouTube's video disclosure. YouTube Studio showed No selected under AI use. [YouTube disclosure guidance](https://support.google.com/youtube/answer/14328491)
- The manual English SRT is serving as track `AUieDaYYMKnMt6pM5jcFiFUTjN5ROMjGXB0q9k-uY3jR-fulZKbnjV7S`. The video also has YouTube's automatic English track.
- Installed the approved cover with “Don't Cook With This” beside butter and “Cook With This” beside olive oil. YouTube served a 1280 × 720 image with the complete approved art in the center. The separate vertical thumbnail endpoint returned 404 at verification. [Verified cover](https://i.ytimg.com/vi/yaDjDlwcYlI/maxresdefault.jpg)
- The description links to the free presentation, includes chapters, and clarifies the study's groups. At 0:08–0:12 the approved spoken line says 60 men switched to olive oil. The study enrolled 60 men in total and split them between olive oil and argan oil. The 17.4% change was reported for the olive-oil arm. [Original study](https://pubmed.ncbi.nlm.nih.gov/23472458/)

## Paid placement and tracking

- **Not serving.** The connected Ads account `342-717-0837` has no matching Great Again T campaign, ad group or S04 ad. The Daniel Rose Marketing MCC `324-458-6445` has no enabled child account. The repository draft contains the video ID and reviewed copy. No campaign, ad group or ad ID has been assigned. [Campaign draft](../scripts/ads/api/dgen-ads/ra31-gat-s04.json)
- The paid URL returned HTTP 200 with all UTM parameters and a synthetic `gclid` preserved at the sales-page arrival. The YouTube description link also redirected with its UTM parameters intact. Account auto-tagging is enabled. The live order and thank-you pages returned HTTP 200, and the live payment script contains the Great Again T purchase tag. [Paid destination](https://shop.sixpackabs.com/pages/great-again-t?utm_source=google&utm_medium=video_ad&utm_campaign=gat-s04-cooking-oil&utm_content=9x16)
- The sales page's order links omit the arrival tags. Its published `gat.js` has no `gclid`, UTM or `gat_attr` capture. The payment script that saves those values loads on the order and thank-you pages. The site's own code therefore does not demonstrate preserving a new ad click across the normal sales-to-order link. Purchase action `7907328453` is enabled and Secondary. No live paid click or purchase was made in this check.
- The existing SixPackAbs.com brand search ad `831186217897` read back as Approved and Reviewed. S04 has no Google Ads review status. Paid placement awaits an account and daily budget plus the outstanding launch checks.
- Edit Queue remains Finalized with the verified Unlisted URL in its note. Exclude this ad from organic scheduling.
