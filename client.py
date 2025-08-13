#!/usr/bin/env python3
import asyncio
from fastmcp import Client

# Your Cloud Run MCP server URL (now with unauthenticated access)
# Adding trailing slash to avoid 307 redirect
mcp_server_url = "https://zoo-mcp-server-670592827750.us-central1.run.app/mcp/"

# Debug: Print the URL
print(f"Connecting to MCP server at: {mcp_server_url}")

async def main():
    # Create a client using the direct URL approach
    client = Client(mcp_server_url)
    
    try:
        # Use async context manager to handle connection/disconnection
        async with client:
            print("Connected to MCP server")
            
            # Basic server interaction
            print("Sending ping...")
            await client.ping()
            print("Ping successful!")
            
            # List available operations
            print("\nListing available tools:")
            tools = await client.list_tools()
            for tool in tools:
                print(f"- {tool}")
            
            print("\nListing available resources:")
            resources = await client.list_resources()
            for resource in resources:
                print(f"- {resource}")
            
            # Execute operations if tools are available
            if "get_animals_by_species" in tools:
                print("\nCalling get_animals_by_species tool with 'lion' parameter:")
                result = await client.call_tool("get_animals_by_species", {"species": "lion"})
                print(f"Result: {result}")
            
            if "get_animal_details" in tools:
                print("\nCalling get_animal_details tool with 'Leo' parameter:")
                result = await client.call_tool("get_animal_details", {"name": "Leo"})
                print(f"Result: {result}")
    
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

# Run the async function
if __name__ == "__main__":
    asyncio.run(main())
