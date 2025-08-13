#!/usr/bin/env python3
"""
In-memory tests for the MCP server using pytest fixtures.
Based on FastMCP testing patterns from https://gofastmcp.com/patterns/testing

This test imports and uses the actual FastMCP server from server.py.
"""

import pytest
import asyncio
from fastmcp import Client

# Import the MCP server from server.py
from server import mcp, get_animals_by_species, get_animal_details, ZOO_ANIMALS

@pytest.fixture
def mcp_server():
    """Return the actual MCP server from server.py for testing."""
    return mcp

@pytest.mark.asyncio
async def test_get_animals_by_species(mcp_server):
    """Test the get_animals_by_species tool."""
    # Pass the server directly to the Client constructor
    async with Client(mcp_server) as client:
        # Test with lions
        result = await client.call_tool("get_animals_by_species", {"species": "lion"})
        lions = result.data
        # Count how many lions are in the ZOO_ANIMALS list
        expected_lions = len([animal for animal in ZOO_ANIMALS if animal["species"].lower() == "lion"])
        assert len(lions) == expected_lions, f"Should find {expected_lions} lions"
        
        # Test with penguins
        result = await client.call_tool("get_animals_by_species", {"species": "penguin"})
        penguins = result.data
        # Count how many penguins are in the ZOO_ANIMALS list
        expected_penguins = len([animal for animal in ZOO_ANIMALS if animal["species"].lower() == "penguin"])
        assert len(penguins) == expected_penguins, f"Should find {expected_penguins} penguins"
        
        # Test with non-existent species
        result = await client.call_tool("get_animals_by_species", {"species": "unicorn"})
        unicorns = result.data
        assert len(unicorns) == 0, "Should find no unicorns"

@pytest.mark.asyncio
async def test_get_animal_details(mcp_server):
    """Test the get_animal_details tool."""
    # Pass the server directly to the Client constructor
    async with Client(mcp_server) as client:
        # Test with known animal
        result = await client.call_tool("get_animal_details", {"name": "Leo"})
        leo = result.data
        assert leo["name"] == "Leo", "Should find Leo"
        assert leo["species"] == "lion", "Leo should be a lion"
        
        # Test with another known animal
        result = await client.call_tool("get_animal_details", {"name": "Waddles"})
        waddles = result.data
        assert waddles["name"] == "Waddles", "Should find Waddles"
        assert waddles["species"] == "penguin", "Waddles should be a penguin"
        
        # Test with non-existent animal
        result = await client.call_tool("get_animal_details", {"name": "Unicorn"})
        unicorn = result.data
        # The server.py implementation returns {} for non-existent animals
        # But the actual result from the FastMCP client might be None or {}
        # Let's handle both cases
        assert unicorn is None or unicorn == {}, "Should return None or empty dict for non-existent animal"

@pytest.mark.asyncio
async def test_error_handling(mcp_server):
    """Test error handling in the MCP server."""
    async with Client(mcp_server) as client:
        # Test with missing required parameter
        with pytest.raises(Exception) as excinfo:
            await client.call_tool("get_animals_by_species", {})
        assert "required property" in str(excinfo.value).lower() or "missing" in str(excinfo.value).lower()
        
        # Test with non-existent tool
        with pytest.raises(Exception) as excinfo:
            await client.call_tool("non_existent_tool", {})
        assert "non_existent_tool" in str(excinfo.value).lower() or "not found" in str(excinfo.value).lower()

# For running the tests directly (not using pytest)
if __name__ == "__main__":
    print("This file is designed to be run with pytest. Please use:")
    print("pytest -xvs test_mcp_inmemory.py")
