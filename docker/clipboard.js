// noVNC only offers a clipboard side panel. This links the browser clipboard to the desktop directly:
// copy in the desktop -> paste on your computer, and copy on your computer -> paste in the desktop.
// The browser asks once for clipboard permission. Needs http://localhost or https (browser rule).
import UI from './app/ui.js';

let last = '';
setInterval(() => {                       // UI.rfb is created on connect and again on every reconnect
  const rfb = UI.rfb;
  if (!rfb || rfb.labClipboard) return;
  rfb.labClipboard = true;
  rfb.addEventListener('clipboard', (e) => {
    last = e.detail.text;
    navigator.clipboard.writeText(last).catch(() => {});
  });
  toDesktop();
}, 500);

function toDesktop() {
  navigator.clipboard.readText().then((text) => {
    if (UI.rfb && text && text !== last) { last = text; UI.rfb.clipboardPasteFrom(text); }
  }).catch(() => {});
}
window.addEventListener('focus', toDesktop);   // coming back from another window or tab
