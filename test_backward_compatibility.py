"""
Test backward compatibility and basic functionality
"""

import sys
from pathlib import Path

# Add the current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from models import Memory, MemoryType, BilingualContent, Methodology
from storage import StorageManager
import tempfile
import shutil

def test_backward_compatibility():
    """Test that old memory formats (without new fields) still work"""
    print("🧪 Testing backward compatibility...")
    
    # Create a temporary storage directory
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        storage = StorageManager(temp_path)
        
        # Test 1: Create a memory with only old fields
        print("1. Creating memory with basic fields...")
        old_memory = Memory(
            what_happened=BilingualContent(zh="测试事件", en="Test event"),
            memory_type=MemoryType.GENERAL_EXPERIENCE
        )
        old_memory.id = "test-old-memory-001"
        saved_path = storage.save_memory(old_memory)
        print(f"   ✓ Memory saved to {saved_path}")
        
        # Test 2: Load the memory back
        print("2. Loading saved memory...")
        loaded_memory = storage.load_memory("test-old-memory-001")
        assert loaded_memory is not None, "Memory should be loaded"
        assert loaded_memory.id == "test-old-memory-001"
        assert loaded_memory.what_happened.zh == "测试事件"
        print(f"   ✓ Memory loaded successfully")
        
        # Test 3: Create and save a methodology
        print("3. Creating and saving methodology...")
        methodology = Methodology(
            name=BilingualContent(zh="测试方法论", en="Test methodology"),
            description=BilingualContent(zh="测试描述", en="Test description"),
            problem_solving_methods=BilingualContent(zh="测试方法", en="Test methods"),
            thinking_logic=BilingualContent(zh="测试逻辑", en="Test logic"),
            category="testing",
            tags=["test", "demo"]
        )
        methodology.id = "test-methodology-001"
        methodology_path = storage.save_methodology(methodology)
        print(f"   ✓ Methodology saved to {methodology_path}")
        
        # Test 4: Load the methodology back
        print("4. Loading saved methodology...")
        loaded_methodology = storage.load_methodology("test-methodology-001")
        assert loaded_methodology is not None, "Methodology should be loaded"
        assert loaded_methodology.id == "test-methodology-001"
        assert loaded_methodology.name.zh == "测试方法论"
        print(f"   ✓ Methodology loaded successfully")
        
        # Test 5: Link memory and methodology
        print("5. Linking memory and methodology...")
        storage.link_memory_and_methodology(loaded_memory, loaded_methodology)
        re_saved_path = storage.save_memory(loaded_memory)
        re_saved_methodology_path = storage.save_methodology(loaded_methodology)
        print(f"   ✓ Linked and re-saved successfully")
        
        # Test 6: Get methodology by memory ID
        print("6. Testing get_methodology_by_memory_id...")
        linked_methodology = storage.get_methodology_by_memory_id("test-old-memory-001")
        assert linked_methodology is not None, "Should find linked methodology"
        assert linked_methodology.id == "test-methodology-001"
        print(f"   ✓ Got linked methodology successfully")
        
        print("\n✅ All tests passed! Backward compatibility verified!")

if __name__ == "__main__":
    test_backward_compatibility()
