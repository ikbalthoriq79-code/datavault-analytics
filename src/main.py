"""
DataVault - Main entry point
"""
import asyncio
from src.orchestrator import DataVaultOrchestrator

async def main():
    orchestrator = DataVaultOrchestrator()
    await orchestrator.start()

if __name__ == "__main__":
    asyncio.run(main())
