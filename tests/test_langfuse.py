"""
Test Langfuse integration.
"""

from core.langfuse_config import langfuse_client, track_llm_generation

def test_langfuse():
    if not langfuse_client:
        print("❌ Langfuse not configured")
        return False
    
    # Test tracking
    track_llm_generation(
        name="test_generation",
        model="test-model",
        input_text="Hello, world!",
        output_text="Hi there!",
        metadata={"test": True}
    )
    
    print("✅ Langfuse test successful!")
    print("   Check dashboard at: https://cloud.langfuse.com")
    return True

if __name__ == "__main__":
    test_langfuse()