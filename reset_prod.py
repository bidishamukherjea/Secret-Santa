"""
Script to reset the Secret Santa app for production deployment
This will delete the data file and reset everything to initial state
"""
import os
import json

DATA_FILE = 'secret_santa_data.json'

def reset_to_production():
    """Reset the app to production state - deletes all data"""
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)
        print(f"✅ Deleted {DATA_FILE}")
        print("🔄 App will initialize with default friends list on next run")
    else:
        print(f"ℹ️  {DATA_FILE} doesn't exist - already in clean state")
    
    print("\n📝 Default friends list:")
    default_friends = ["Bidisha", "Kapil", "Soumi", "Dipesh", "Anish", "Daniel"]
    for i, friend in enumerate(default_friends, 1):
        print(f"   {i}. {friend}")
    
    print("\n💡 To change the default friends list, edit app.py line 34")

if __name__ == '__main__':
    print("🔄 Resetting Secret Santa app for production...")
    print("=" * 60)
    response = input("\n⚠️  This will DELETE all current data. Continue? (yes/no): ")
    
    if response.lower() in ['yes', 'y']:
        reset_to_production()
        print("\n✅ Reset complete! Start the app to begin fresh.")
    else:
        print("\n❌ Reset cancelled.")

