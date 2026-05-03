"""
File Writer Tool
────────────────
Parses code blocks from agent output and saves them as individual files
in the output/ directory.
"""

import os
import re
from config import OUTPUT_DIR


def extract_code_blocks(text: str) -> list[tuple[str, str]]:
    """
    Extract filename-tagged code blocks from agent output.
    
    Looks for patterns like:
        ```filename: MyClass.cs
        // code here
        ```
    
    Returns a list of (filename, code_content) tuples.
    """
    # Pattern: ```filename: SomeName.cs  (with optional language hint)
    pattern = r"```(?:csharp\s+)?filename:\s*(.+?)\s*\n(.*?)```"
    matches = re.findall(pattern, text, re.DOTALL)

    if not matches:
        # Fallback: try to find any ```csharp blocks and name them generically
        fallback_pattern = r"```(?:csharp|cs)\s*\n(.*?)```"
        fallback_matches = re.findall(fallback_pattern, text, re.DOTALL)
        if fallback_matches:
            results = []
            for i, code in enumerate(fallback_matches):
                # Try to extract class name from the code
                class_match = re.search(r"class\s+(\w+)", code)
                if class_match:
                    filename = f"{class_match.group(1)}.cs"
                else:
                    filename = f"GeneratedCode_{i + 1}.cs"
                results.append((filename, code.strip()))
            return results

    return [(fname.strip(), code.strip()) for fname, code in matches]


def save_code_to_output(text: str) -> dict:
    """
    Parse the agent's output for code blocks and save each to output/.
    
    Returns a dict with:
        - saved_files: list of saved file paths
        - file_count: number of files saved
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    code_blocks = extract_code_blocks(text)
    saved_files = []

    if not code_blocks:
        # Last resort: save the entire text as a single file
        filepath = os.path.join(OUTPUT_DIR, "GeneratedCode.cs")
        # Try to extract any code-like content
        code_content = text
        # Remove markdown formatting if present
        code_content = re.sub(r"```\w*\n?", "", code_content)
        code_content = re.sub(r"```", "", code_content)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(code_content.strip())
        saved_files.append(filepath)
    else:
        for filename, code in code_blocks:
            # Sanitize but preserve slashes for directory structure
            safe_filename = re.sub(r'[<>:"|?*]', "_", filename)
            # Ensure no absolute paths escaping the output dir
            safe_filename = safe_filename.lstrip("/\\")
            filepath = os.path.join(OUTPUT_DIR, safe_filename)

            # Create any necessary directories
            os.makedirs(os.path.dirname(filepath), exist_ok=True)

            with open(filepath, "w", encoding="utf-8") as f:
                f.write(code)
            saved_files.append(filepath)

    return {
        "saved_files": saved_files,
        "file_count": len(saved_files),
    }
