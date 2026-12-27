# Connecting a generation site

## OpenArt (default)

1. In the Claude app or claude.ai: **Settings → Plugins → Add (top right) → Add custom connector**. (If the menu looks different, look for "Connectors" in Settings.) For Korean users the menu reads 설정 → 플러그인 → 추가 → 커스텀 커넥터 추가.
2. Enter `https://mcp.openart.ai/mcp` and log in with an OpenArt account. No API key is needed.
3. For Claude Code, run `claude mcp add --transport http openart https://mcp.openart.ai/mcp` in a terminal and log in.
4. Generation is paid with the credits on the user's OpenArt account.

## Higgsfield

1. Same menu → Add custom connector → `https://mcp.higgsfield.ai/mcp` → log in with a Higgsfield account.
2. For Claude Code: `claude mcp add --transport http higgsfield https://mcp.higgsfield.ai/mcp`, then log in.
- The Higgsfield MCP works only with a paid subscription.

## PixVerse

Coming in a later version.

## No account yet - rules for showing sign-up links

- Show them only when the user says they have no account or the connection fails for lack of one. Never show them to users who are already connected.
- Read `referral.json`. If the site has a `referral` value, show that link; if it is empty, show the `signup` address.
- With a referral link, **always** put the disclosure right next to it: `disclosure_en` for English, `disclosure_ko` for Korean, the same sentence translated for other languages.
- Do not open the link or redirect the user. The user clicks it.
- If `in_app_allowed` is false or missing for a site, show only its `signup` address.
- Show the `independence_en` / `independence_ko` sentence once with the sign-up guidance.
- Text links only, no site logos or brand images.
- Tell the user to open the link in their default browser and sign up in that same browser.
- Use the referral link exactly as written in `referral.json`. Do not shorten it or point it to another page.

Example:
> No Higgsfield account yet? Sign up here → [link]
> (Creator referral link: if you sign up and pay through it, the creator earns a commission. Your price stays the same.)
