"""The tests bring their own Painter. One that happens to be running has nothing to do with them, so
the clients that they start look for the bridge where there is none."""
import os

os.environ["SP_MCP_BRIDGE_PORT"] = "9"
