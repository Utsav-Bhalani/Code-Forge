import asyncio
import os
import sys
import time
from dotenv import load_dotenv
from google.genai import types
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

from agent import root_agent
# Import specialized agents for the runner
from code_optimizer_agent import code_optimizer_agent
from security_agent import security_agent
from documentation_agent import documentation_agent
from testing_agent import testing_agent

load_dotenv()

# Check if using Vertex AI (recommended for Cloud Run)
use_vertex_ai = os.environ.get('GOOGLE_GENAI_USE_VERTEXAI', 'False').lower() == 'true'

if use_vertex_ai:
    print(" Using Vertex AI (no API key required)")
else:
    # Verify API key for local development
    google_api_key = os.environ.get('GOOGLE_API_KEY', '')
    if not google_api_key:
        print(" GOOGLE_API_KEY is not set! Please set it in your .env file or set GOOGLE_GENAI_USE_VERTEXAI=True")
        sys.exit(1)
    print(" API key is configured.")

async def analyze_code(code_input, runner, session_service):
    """Analyze code using the Multi-Agent Code Optimizer."""
    # Set up session using the provided service
    session = session_service.create_session(
        app_name="multi_agent_code_optimizer", user_id="cli_user"
    )
    
    # Create query
    query = f"Please analyze and optimize the following code:\n\n{code_input}"
    content = types.Content(role="user", parts=[types.Part(text=query)])
    
    print(f"\n Analyzing code...")
    print("This may take a few minutes as we perform comprehensive analysis.")
    
    # Process events and collect final response
    result = ""
    agent_count = 0
    
    async for event in runner.run_async(
        session_id=session.id,
        user_id="cli_user",
        new_message=content
    ):
        # Track agent operations
        if hasattr(event, 'content') and hasattr(event.content, 'parts'):
            for part in event.content.parts:
                if hasattr(part, 'function_call') and hasattr(part.function_call, 'name'):
                    agent_name = part.function_call.name
                    if agent_name in ['code_optimizer', 'security_analyst', 'documentation_specialist', 'testing_specialist']:
                        agent_count += 1
                        print(f" Agent #{agent_count}: {agent_name} is analyzing...")
                elif hasattr(part, 'function_response'):
                    print(f" Agent analysis completed")
        
        # Get final response
        if hasattr(event, 'is_final_response') and event.is_final_response:
            if hasattr(event, 'content') and hasattr(event.content, 'parts'):
                for part in event.content.parts:
                    if hasattr(part, 'text') and part.text:
                        result += part.text
    
    return result

async def main():
    print("\n============================================")
    print(" MULTI-AGENT CODE OPTIMIZER - CLI INTERFACE")
    print("============================================")
    
    # Initialize SessionService and Runner once
    session_service = InMemorySessionService()
    runner = Runner(
        agent=root_agent,  # The main orchestrator
        session_service=session_service,
        app_name="multi_agent_code_optimizer",
    )

    # Get code input from args or prompt user
    if len(sys.argv) > 1:
        # Code provided as command line argument
        code_input = sys.argv[1]
    else:
        # Interactive mode - get code from user
        print("\nEnter your code to analyze (press Enter twice when done):")
        lines = []
        while True:
            line = input()
            if line == "" and lines and lines[-1] == "":
                break
            lines.append(line)
        code_input = "\n".join(lines[:-1])  # Remove the last empty line
    
    if not code_input.strip():
        print(" No code provided. Exiting.")
        return
    
    try:
        start_time = time.time()
        # Pass runner and session_service to the analysis function
        result = await analyze_code(code_input, runner, session_service)
        end_time = time.time()
        
        print("\n============================================")
        print(f"ANALYSIS COMPLETED IN {round(end_time - start_time, 1)} SECONDS")
        print("============================================")
        
        print(result)
        
    except Exception as e:
        print(f"\n Error during analysis: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
