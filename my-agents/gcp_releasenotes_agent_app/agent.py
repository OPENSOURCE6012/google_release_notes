# from google.adk.agents import Agent
# from toolbox_core import ToolboxSyncClient

# toolbox = ToolboxSyncClient("https://toolbox1-807379743631.us-central1.run.app")

# # Load all the tools
# tools = toolbox.load_toolset('my_bq_toolset')

# root_agent = Agent(
#     name="gcp_releasenotes_agent",
#     model="gemini-2.5-flash",
#     description=(
#         "Agent to answer questions about Google Cloud Release notes."
#     ),
#     instruction=(
#         "You are a helpful agent who can answer user questions about the Google Cloud Release notes. Use the tools to answer the question"
#     ),
#     tools=tools,
# )


# import os
# from google.adk.agents import Agent
# from toolbox_core import ToolboxSyncClient

# # This looks for the URL in your .env file, or defaults to local for Cloud Shell
# toolbox_url = os.environ.get("TOOLBOX_URL", "https://toolbox1-807379743631.us-central1.run.app")
# toolbox = ToolboxSyncClient(toolbox_url)
import os
import google.auth
import google.auth.transport.requests
from google.adk.agents import Agent
from toolbox_core import ToolboxSyncClient

toolbox_url = os.environ.get(
    "TOOLBOX_URL",
    "https://toolbox-807379743631.us-central1.run.app"
)

tools = []
try:
    print(f"Connecting to Toolbox at: {toolbox_url}")

    # Get identity token for Cloud Run authentication
    credentials, project = google.auth.default()
    auth_request = google.auth.transport.requests.Request()
    credentials.refresh(auth_request)

    toolbox = ToolboxSyncClient(
        toolbox_url,
        client_headers={"Authorization": f"Bearer {credentials.token}"}
    )
    tools = toolbox.load_toolset("my_bq_toolset")
    print(f"Successfully loaded {len(tools)} tool(s).")
except Exception as e:
    print(f"ERROR: Toolbox connection failed: {e}")
    raise

root_agent = Agent(
    name="gcp_releasenotes_agent",
    model="gemini-2.5-flash",
    description="Agent to answer questions about Google Cloud Release notes.",
    instruction=(
        "You are a helpful agent who can answer user questions about "
        "Google Cloud Release notes. Use the available tools to answer."
    ),
    tools=tools,
)