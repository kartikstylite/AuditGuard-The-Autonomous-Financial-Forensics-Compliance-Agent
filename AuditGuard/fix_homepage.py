import os

def add_redirect_to_main():
    main_path = os.path.join("src", "api", "main.py")
    
    # Read the current code
    with open(main_path, "r") as f:
        code = f.read()
    
    # Check if we already added the redirect
    if "RedirectResponse" in code:
        print("Redirect already exists! You just need to restart the server.")
        return

    # Prepare the new import and the root route
    new_import = "from fastapi.responses import RedirectResponse"
    
    new_route = """
@app.get("/", include_in_schema=False)
async def root():
    return RedirectResponse(url="/docs")
"""

    # Inject the import at the top
    code = new_import + "\n" + code
    
    # Inject the new route before the startup event
    if "@app.on_event" in code:
        code = code.replace("@app.on_event", new_route + "\n@app.on_event")
    else:
        # Fallback if structure is different
        code = code + new_route

    # Save the updated code
    with open(main_path, "w") as f:
        f.write(code)
    
    print("SUCCESS: Homepage redirect added!")
    print("Now restart your server.")

if __name__ == "__main__":
    add_redirect_to_main()
