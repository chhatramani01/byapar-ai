// Open the side panel on toolbar click. No background monitoring, no
// tab scraping: import happens only from the panel on explicit action.
chrome.sidePanel?.setPanelBehavior({ openPanelOnActionClick: true }).catch(() => {});
