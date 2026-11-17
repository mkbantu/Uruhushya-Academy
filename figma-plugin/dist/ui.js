/**
 * Figma OpenCode MCP Bridge — Plugin UI TypeScript types.
 *
 * This file documents the message types flowing between the plugin UI
 * and the plugin main code (code.ts), as well as the UI ↔ WebSocket bridge.
 *
 * In v0.1.0, the UI logic is inlined in ui.html for simplicity.
 * This file serves as type reference and can be compiled for stricter builds.
 *
 * Communication flow:
 *   WebSocket ← → UI (inline JS in ui.html) ← postMessage → Plugin main (code.ts)
 */
export {};
