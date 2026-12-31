---
name: file-hosting
description: "Choose the right file hosting or transfer method based on audience, duration, sensitivity, size and edit needs. Use when sharing a file, creating a public or private link, uploading to Drive/Dropbox/Box/OneDrive, or deciding between temporary Muse storage and lasting accounts. Triggers: 'share this file', 'create a link', 'upload to Drive', 'send a large file', 'host this'."
type: workflow
lifecycle: active
version: 1.2
---

# File Hosting

Select the destination that matches who needs the file, for how long, whether they will edit it, and how sensitive it is. Prefer the user's existing accounts. Never use anonymous hosts.

## When to use
- User needs to share, host or transfer a file temporarily or permanently.
- Choosing between Muse built-in storage, Google Drive, Dropbox, Box, OneDrive or public transfer services.
- Setting permissions, expiry or verifying a share link.

## When NOT to use
- Publishing a page or app you built — use artifact sharing instead.
- Attaching a small file directly to email/message when simpler.
- On confidential VMs where public links are forbidden (explain and let the user decide).

## Choose where the file goes
- Determine audience, duration and edit needs. If only the user needs it, the chat file link or Library download is sufficient.
- Use the service and account the user named or already approved; do not suggest alternatives to a firm choice.
- For a quick public link with no service chosen, use Muse's built-in storage (up to 48 h). Request shorter TTL with `--ttl-hours` when appropriate; delete early with `/opt/hatch/bin/remote-storage delete-file --url URL`.
- When the file must last longer, reach only named people, be edited together, or exceed 1.5 GiB, recommend a storage account the user already has and ask before uploading.
- On a confidential VM, Muse cannot create a public link. Explain and let the user decide whether a copy may leave the VM.

## Keep files away from risky hosts
- Never choose anonymous hosts (catbox.moe, litterbox, transfer.sh, etc.). Never try another host after one refuses.
- Prefer established services with clear ownership, privacy terms and access controls. Sensitive files go only to destinations fit for that data and only to intended people.

## When the user has no account
- Start with Muse's built-in storage. If limits do not fit, use an established transfer service such as SwissTransfer. Check current size limit, expiry and verification steps before relying on it.
- Recipients can often open Drive/Dropbox/OneDrive links without an account; the sender still needs one to upload.
- A temporary transfer does not satisfy a request for lasting storage. State when the link will stop working.

## Match access to the audience
- Keep stored copies private unless the user explicitly wants them shared. Give edit rights only when asked. Check what the destination folder already shares.
- Anyone can forward a link that opens for anyone. Say so and set expiry or password when the service supports it.
- Never make a file public merely to bypass an access error.

## Upload, verify and hand over
- Confirm file, version and destination. Check size against limits. Keep the original. Replace an existing remote file only when that is the request.
- Wait for completion, then verify remote name, size and location. Open a preview when conversion might have altered content.
- After a timeout, look for the uploaded file before retrying. If you cannot tell whether it arrived, do not retry.
- Use the link the service returns. Check permissions and, when possible, open it as the recipient would.
- Return the link with who can open it and when it expires. If upload or check failed, keep the file and state what remains.

## Verification checklist
- [ ] Audience, duration, edit needs and sensitivity assessed
- [ ] Correct service chosen (or Muse temporary confirmed)
- [ ] Upload completed and remote file verified (name, size, location)
- [ ] Permissions and expiry match request; link tested if possible
- [ ] User informed of who can access and when it expires
- [ ] No anonymous or risky hosts used

## Armadilhas comuns
- Assumir que link público é seguro porque o usuário não mencionou sensibilidade.
- Tentar host anônimo após falha de um serviço estabelecido.
- Não informar expiração ou quem pode acessar.
- Re-tentar upload sem verificar se o arquivo já chegou (risco de duplicata).
- Sugerir alternativa quando o usuário já escolheu serviço/conta.

## Changelog
- 1.2 (2026-12-31): Adicionada seção Armadilhas comuns; version e triggers expandidos. Procedimento e checklist preservados.
- 1.1: Estrutura inicial sólida com when/when not, checklist e regras de segurança.
