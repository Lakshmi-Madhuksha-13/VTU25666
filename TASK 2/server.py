from datetime import datetime
from pathlib import Path
import os
import re
import random
from mcp.server.mcpserver import MCPServer

# Initialize the server
mcp = MCPServer("CreativeStoryServer")


@mcp.tool()
def write_creative_story(prompt: str, filename: str = "") -> str:
    """
    Creates a creative story from the given prompt (topic) dynamically
    and saves it as a text file. No external API keys are required.
    """

    # Error Handling - check empty prompt
    if not prompt or not prompt.strip():
        return "Error: Please provide a story topic."

    # Validate filename if provided (prevent directory traversal)
    if filename:
        cleaned_filename = os.path.basename(filename)
        cleaned_filename = re.sub(r'[\\/*?:"<>|]', "", cleaned_filename)
        if not cleaned_filename:
            return "Error: Invalid filename provided."
        filename = cleaned_filename

    # Save the story (create stories folder automatically)
    stories_folder = Path(__file__).resolve().parent / "stories"
    stories_folder.mkdir(exist_ok=True)

    # Generate filename if user does not provide one
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"story_{timestamp}.txt"

    # Make sure filename has .txt extension
    if not filename.lower().endswith(".txt"):
        filename += ".txt"

    # Generate the story dynamically using the local engine
    story = generate_local_story(prompt)

    # Save the story file
    filepath = stories_folder / filename

    try:
        with open(filepath, "w", encoding="utf-8") as file:
            file.write(f"Prompt:\n{prompt}\n\nStory:\n{story}")
    except Exception as e:
        return f"Error writing file to disk: {e}"

    # Return MCP Response (Short preview to avoid returning massive outputs)
    preview_limit = 300
    story_preview = story[:preview_limit] + "..." if len(story) > preview_limit else story
    
    return (
        f"Story generated successfully!\n\n"
        f"Topic:\n{prompt}\n\n"
        f"File:\n{filename}\n\n"
        f"Saved location:\n{filepath}\n\n"
        f"Story Preview:\n{story_preview}"
    )


def generate_local_story(prompt: str) -> str:
    """
    Generates a dynamic, complete story incorporating the topic in a structured narrative
    without using any external LLM, local models, or API keys.
    Uses randomized story templates to ensure variety.
    """
    
    templates = [
        # Template 1: Adventurous/Mystery Focus
        f"""THE LEGEND OF THE UNKNOWN

The morning fog hung low over the valley when the truth finally surfaced. For years, the people of the town had ignored the rumors, but today was different. Today, everyone was talking about: {prompt}.

A young explorer named Julian sat at the edge of the old stone bridge, checking his gear. "Many have searched," he muttered, "but they didn't know what to look for." 

Suddenly, Clara, the local archivist, ran up to him holding an ancient map. "Julian, look at this! The ley lines converge exactly where {prompt} is supposed to be!"

Determined to uncover the mystery, they set off toward the Whispering Woods. After hours of navigating through dense undergrowth, they found a hidden cavern door marked with ancient symbols. Using a heavy brass key they had uncovered weeks ago, Julian unlocked the door.

Inside, they found a chamber filled with relics of a forgotten era. In the center, glowing with a soft, pulsing light, was a pedestal. As they approached, they realized that the ancient prophecies were true. 

"We found it," Clara whispered in awe. 

Julian smiled, knowing their discovery would change everything. The adventure had only just begun.

THE END""",

        # Template 2: Science Fiction/Discovery Focus
        f"""PROJECT NEXUS: DISCOVERY

The consoles hummed with energy as the final sequence initiated. Dr. Evelyn Vance watched the data streams cascade down the screens, her heart pounding. The experiment had succeeded, proving the existence of: {prompt}.

Her assistant, Leo, pushed his glasses up his nose, staring at the telemetry. "Doctor, this isn't just a simple phenomenon. Look at the spatial fluctuations. It corresponds exactly to {prompt}."

"Prepare the retrieval drones," Evelyn commanded, her voice steady despite the adrenaline. "We only have a small window before the rift closes."

A loud warning alarm blared. The power levels fluctuated wildly, casting long shadows across the laboratory walls. Evelyn refused to back down. "Stabilize the magnetic containment! We cannot lose this data."

Leo tapped furiously on his console. "Containment holding at eighty-four percent. Drones are returning."

As the containment chamber cooled, a small metallic cylinder rose from the floor. Within it lay the proof they had sought for over a decade. They had unlocked a secret that would redefine humanity's understanding of the cosmos.

"We did it," Leo said, letting out a breath he didn't know he was holding.

Evelyn stared at the artifact. "No, Leo. We've just opened the door."

THE END""",

        # Template 3: Suspenseful/Supernatural Focus
        f"""THE WHISPER IN THE DARK

Nobody in the coastal town of Blackwood wanted to discuss it. It was a secret kept under lock and key, a silent pact shared among the elders. Yet, the shadows could not hide the truth about: {prompt}.

A curious journalist named Sarah had arrived from the city, ignoring the warning signs posted along the main highway. "Secrets don't stay buried," she thought to herself.

She confronted the village elder, Thomas, at his cabin. "Tell me the truth," Sarah demanded, placing her recorder on the wooden table. "I know about {prompt}."

Thomas sighed, staring out the window at the stormy sea. "Some stones are best left unturned, child. The sea remembers what we try to forget."

That night, guided by a faint light, Sarah crept down to the abandoned shoreline. The waves crashed violently against the jagged cliffs. Near a hidden alcove, she felt a sudden drop in temperature. 

She turned her flashlight toward the wet stones, revealing a carving that had been hidden for centuries. It was the key to the entire mystery. 

A shadow moved behind her. Sarah turned quickly, but there was only the cold ocean breeze, and the sudden realization that she was no longer alone.

THE END"""
    ]
    
    # Pick a random template to guarantee variation for different generations
    return random.choice(templates)


if __name__ == "__main__":
    mcp.run(transport="stdio")
