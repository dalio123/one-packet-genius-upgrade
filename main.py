#!/usr/bin/env python3
"""
One Packet, One Genius Upgrade entry.
Writes a single vivid sentence to /output/entry.txt
"""
import os

def main():
    # The single best real-world upgrade for instant noodles
    # Fermented black bean paste (douchi) adds deep umami; fried shallots give aroma and crunch
    sentence = (
        "Swirl in a spoonful of fermented black bean paste and finish with crisp fried shallots — "
        "the umami depth and crunch turn instant broth into a restaurant ramen."
    )
    
    # Ensure output directory exists
    os.makedirs("/output", exist_ok=True)
    
    # Write the entry
    with open("/output/entry.txt", "w") as f:
        f.write(sentence)
    
    print(f"Entry written: {sentence}")
    print(f"Length: {len(sentence)} characters")

if __name__ == "__main__":
    main()