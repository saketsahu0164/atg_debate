import os
from debate_graph import debate_app  # Imports the compiled LangGraph app

def generate_visual_dag(output_path="dag.png"):
    """
    Generates a visual representation of the LangGraph workflow.
    Requires: pip install pyppeteer (or a system with Graphviz/Mermaid support)
    """
    print(f"Generating DAG diagram at: {output_path}...")
    
    try:
        # Generate the image data using Mermaid
        # .draw_mermaid_png() returns the raw bytes of the image
        png_data = debate_app.get_graph().draw_mermaid_png()
        
        # Write the bytes to a file
        with open(output_path, "wb") as f:
            f.write(png_data)
            
        print("Successfully saved DAG diagram.")
        
    except Exception as e:
        print(f"Error generating visual graph: {e}")
        print("\nAlternative: Copy the following Mermaid code to https://mermaid.live")
        print("-" * 30)
        # Fallback to printing the Mermaid string if PNG generation fails
        print(debate_app.get_graph().draw_mermaid())
        print("-" * 30)

if __name__ == "__main__":
    generate_visual_dag()