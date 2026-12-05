"""Generate scenes for episode using AI service"""
import asyncio
from app.ai_service import AIService
from app.storage import R2Storage

async def generate_episode_scenes(drama_id: str, episode_id: str):
    """Generate scenes for an episode"""
    storage = R2Storage()
    ai_service = AIService()

    # Get drama
    drama = await storage.get_drama(drama_id)
    if not drama:
        print(f"Drama {drama_id} not found")
        return

    # Get episode
    episode = next((e for e in drama.episodes if e.id == episode_id), None)
    if not episode:
        print(f"Episode {episode_id} not found")
        return

    print(f"Generating scenes for Episode {episode_id}: {episode.title}")
    print(f"Description: {episode.description}")

    # Generate episode with scenes
    new_episode = await ai_service.create_episode(
        drama=drama,
        episode=episode
    )

    print(f"\nGenerated {len(new_episode.scenes)} scenes:")
    for scene in new_episode.scenes:
        print(f"  - {scene.id}")
        print(f"    {scene.description[:100]}...")

    # Update episode in drama
    for i, ep in enumerate(drama.episodes):
        if ep.id == episode_id:
            drama.episodes[i] = new_episode
            break

    # Save drama
    await storage.save_drama(drama)
    print(f"\nSaved updated drama with scenes for {episode_id}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 3:
        print("Usage: python generate_episode_scenes.py <drama_id> <episode_id>")
        sys.exit(1)

    drama_id = sys.argv[1]
    episode_id = sys.argv[2]

    asyncio.run(generate_episode_scenes(drama_id, episode_id))
