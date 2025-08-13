#!/usr/bin/env python3
"""
Simple integration test for the MCP server deployed on Cloud Run.
This test verifies basic connectivity, tool discovery, and a simple tool call.
"""

import asyncio
import time
import unittest
from typing import Dict, List, Any

from fastmcp import Client

# MCP server URL
MCP_SERVER_URL = "https://zoo-mcp-server-670592827750.us-central1.run.app/mcp/"

class MCPServerIntegrationTest(unittest.IsolatedAsyncioTestCase):
    """Basic integration test suite for the Zoo MCP Server."""
    
    async def asyncSetUp(self):
        """Set up the test client before each test."""
        self.client = Client(MCP_SERVER_URL)
        self.connection = await self.client.__aenter__()
        print(f"\nConnected to MCP server at {MCP_SERVER_URL}")
    
    async def asyncTearDown(self):
        """Clean up after each test."""
        await self.client.__aexit__(None, None, None)
        print("Disconnected from MCP server")
    
    async def test_01_ping(self):
        """Test basic connectivity with ping."""
        print("\n--- Testing Server Availability ---")
        start_time = time.time()
        await self.client.ping()
        elapsed = time.time() - start_time
        print(f"Ping successful in {elapsed:.4f} seconds")
        self.assertTrue(True)  # If we got here, ping succeeded
    
    async def test_02_list_tools(self):
        """Test listing available tools."""
        print("\n--- Testing Tool Discovery ---")
        tools = await self.client.list_tools()
        print(f"Found {len(tools)} tools:")
        for tool in tools:
            print(f"- {tool.name}: {tool.description.split('.')[0]}")
        
        # Verify expected tools exist
        tool_names = [tool.name for tool in tools]
        self.assertIn("get_animals_by_species", tool_names)
        self.assertIn("get_animal_details", tool_names)
    
    async def test_03_basic_tool_call(self):
        """Test a basic tool call to verify functionality."""
        print("\n--- Testing Basic Tool Call ---")
        
        # Call the get_animals_by_species tool with 'lion' as the species
        print("Calling get_animals_by_species with species='lion'...")
        result = await self.client.call_tool("get_animals_by_species", {"species": "lion"})
        
        # Get the lions from the result
        lions = result.data
        
        # Display the results
        print(f"Found {len(lions)} lions")
        
        # Verify we got some results
        self.assertTrue(len(lions) > 0, "Should find at least one lion")
        
        # Verify we got a result (without trying to access properties directly)
        # The Root objects returned by FastMCP aren't directly subscriptable
        print(f"First lion: {lions[0]}")
        self.assertIsNotNone(lions[0], "Should have a first lion")
        
        # For more detailed verification, we would need to use the get_animal_details tool
        # but we're keeping this test simple
    
async def run_tests():
    """Run all tests in the test suite."""
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(MCPServerIntegrationTest)
    runner = unittest.TextTestRunner()
    await asyncio.to_thread(runner.run, suite)

if __name__ == "__main__":
    print(f"Starting comprehensive tests for MCP server at {MCP_SERVER_URL}")
    asyncio.run(run_tests())
    print("\nAll tests completed!")
