"""Test the integrated episode generate endpoint"""
import asyncio
from app.storage import R2Storage

async def remove_scenes_from_episode(drama_id: str, episode_id: str):
    """Remove scenes from an episode to test the integration"""
    storage = R2Storage()

    # Get drama
    drama = await storage.get_drama(drama_id)
    if not drama:
        print(f"Drama {drama_id} not found")
        return

    # Find and clear scenes from episode
    for episode in drama.episodes:
        if episode.id == episode_id:
            print(f"Episode {episode_id} currently has {len(episode.scenes)} scenes")
            episode.scenes = []
            print(f"Cleared scenes from episode {episode_id}")
            break

    # Save drama
    await storage.save_drama(drama)
    print(f"Saved drama with cleared episode {episode_id}")

if __name__ == "__main__":
    asyncio.run(remove_scenes_from_episode("drama_brw6at6vsqwu", "ep2"))
