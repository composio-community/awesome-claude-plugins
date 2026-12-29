# AstraDesk

Ask about one Windows app running in an [AstraDesk child session](https://github.com/Moresyl/AstraDesk/blob/main/README.en.md). This plugin adds a user-invoked skill. It contains no hooks, executables or server configuration.

## Connect

1. Use an existing AstraDesk installation on a supported Windows host. Run the following with the installed executable.

   ```powershell
   AstraDesk.exe mcp-config claude --read-only --only astradesk_status,astradesk_windows,astradesk_elements
   ```

2. Add the returned entry to your Claude Code MCP configuration. Keep unrelated servers unchanged. Reload the client.
3. Load this directory with `claude --plugin-dir ./astradesk` from its parent. Use `/astradesk:inspect` to check availability.

To install the plugin from this marketplace instead of using a local folder, run the following command in Claude Code.

```text
/plugin install astradesk --marketplace composio-community/awesome-claude-plugins
```

## Example

```text
/astradesk:inspect Is Save enabled in the active window?
```

The skill looks up the button through Windows UI Automation. It reports a disabled button only after a complete scan with a unique match and a stable session. A partial scan stays inconclusive even with one apparent match. The skill grants no permissions and cannot make a broader MCP connection read-only. Use the restricted server arguments above.

Window titles and accessible control data can reach the client and its model provider. Only use a session authorized for this data. A child session shares the Windows account's permissions.

[Source skill](https://github.com/Moresyl/AstraDesk/tree/474c3f7ff464cbf2a35fd6d3f0e71d8648b8ea4d/skills/astradesk-inspect) · [Privacy](https://github.com/Moresyl/AstraDesk/blob/main/docs/PRIVACY.md#english) · [MIT license](LICENSE)
