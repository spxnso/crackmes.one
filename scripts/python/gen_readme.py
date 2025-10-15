import sys
import pathlib
import yaml

def find_metadata_in_dir(dir_path: pathlib.Path):
    for name in ("metadata.yaml", "metadata.yml"):
        candidate = dir_path / name
        if candidate.exists():
            return candidate
    return None

def load_metadata(path: pathlib.Path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
    except Exception as e:
        print(f"Error reading {path}: {e}")
        sys.exit(2)

def render_readme(meta: dict) -> str:
    get = lambda k: meta.get(k, "")
    url = get("url")
    content = f"""# {get('title')}

**Crackme ID:** {get('id')}  
**Source:** [{url}]({url})  
**Author:** {get('author')}  
**Platform:** {get('platform')}  
**Arch:** {get('arch')}  
**Difficulty:** {get('difficulty')}  
**SHA256:** {get('sha256')}  
**Date solved:** {get('date_solved')}

---

<!-- Add your writeup below this line -->
"""
    return content 

def main():
    if len(sys.argv) != 2:
        print("Usage: python gen_readme.py <solution_dir | path/to/metadata.yml>")
        sys.exit(1)

    arg = pathlib.Path(sys.argv[1])
    if arg.is_dir():
        meta_path = find_metadata_in_dir(arg)
        if meta_path is None:
            print(f"No metadata.yaml or metadata.yml found in {arg}")
            sys.exit(3)
    else:
        if not arg.exists():
            print(f"File not found: {arg}")
            sys.exit(4)
        meta_path = arg

    meta = load_metadata(meta_path)
    if not isinstance(meta, dict):
        print(f"The content of {meta_path} does not look like valid YAML (expected a dictionary).")
        sys.exit(5)

    readme_path = meta_path.parent / "README.md"
    readme_content = render_readme(meta)
    readme_path.write_text(readme_content, encoding="utf-8")
    print(f"Succesfully generated README.md at {readme_path}")

if __name__ == "__main__":
    main()