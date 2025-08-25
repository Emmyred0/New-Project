import os
import json
import logging
from typing import List, Dict, Any, Optional
from cryptography.fernet import Fernet

# Configure logging
logger = logging.getLogger(__name__)

class PersonalAI:
    def __init__(self, name: str = "Assistant", learn_file: str = "learned.json", 
                 chat_file: str = "chats.enc", key_file: str = "chatkey.key"):
        """
        Initialize the PersonalAI instance.
        
        Args:
            name: Name of the AI assistant
            learn_file: Path to the learned responses file
            chat_file: Path to the encrypted chat history file
            key_file: Path to the encryption key file
        """
        self.name = name
        self.memory: List[str] = []
        self.learn_file = learn_file
        self.learned: Dict[str, str] = self.load_learned()
        self.chat_file = chat_file
        self.key_file = key_file
        self.fernet = self.load_or_create_key()
        self.chats: List[Dict[str, str]] = self.load_chats()

    def greet(self) -> str:
        """Generate a greeting message."""
        return f"Hello! I'm {self.name}, your personal AI assistant."

    def remember(self, note: str) -> str:
        """
        Add a note to the AI's memory.
        
        Args:
            note: The note to remember
            
        Returns:
            Confirmation message
        """
        self.memory.append(note)
        return "I've noted that."

    def recall(self) -> str:
        """
        Recall all notes from memory.
        
        Returns:
            String containing all notes or a message if no notes exist
        """
        if not self.memory:
            return "You have no notes yet."
        return "Here are your notes:\n" + "\n".join(f"- {n}" for n in self.memory)

    def learn(self, key: str, response: str) -> str:
        """
        Teach the AI a new response for a given key.
        
        Args:
            key: The key phrase to learn
            response: The response to associate with the key
            
        Returns:
            Confirmation message
        """
        self.learned[key.lower()] = response
        self.save_learned()
        return f"I've learned to respond to '{key}'."

    def save_learned(self) -> None:
        """Save learned responses to file."""
        try:
            with open(self.learn_file, "w", encoding="utf-8") as f:
                json.dump(self.learned, f)
        except Exception as e:
            logger.error(f"Error saving learned responses: {e}")

    def load_learned(self) -> Dict[str, str]:
        """
        Load learned responses from file.
        
        Returns:
            Dictionary of learned responses
        """
        if os.path.exists(self.learn_file):
            try:
                with open(self.learn_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception as e:
                logger.error(f"Error loading learned responses: {e}")
        return {}

    def load_or_create_key(self) -> Fernet:
        """
        Load encryption key or create a new one if it doesn't exist.
        
        Returns:
            Fernet instance for encryption/decryption
        """
        try:
            if os.path.exists(self.key_file):
                with open(self.key_file, "rb") as f:
                    key = f.read()
                # Try to create a Fernet instance to verify the key is valid
                Fernet(key)
            else:
                raise FileNotFoundError("Key file not found")
        except Exception as e:
            logger.error(f"Error loading key: {e}")
            # Generate a new key if there's an error
            key = Fernet.generate_key()
            try:
                with open(self.key_file, "wb") as f:
                    f.write(key)
            except Exception as write_error:
                logger.error(f"Error writing new key: {write_error}")
        return Fernet(key)

    def respond(self, message: str, role: Optional[str] = None) -> str:
        """
        Generate a response to a user message.
        
        Args:
            message: The user's message
            role: Optional role information
            
        Returns:
            The AI's response
        """
        msg = message.strip().lower()
        # Check for learned responses first
        for key in self.learned:
            if key in msg:
                return self.learned[key]
        # Example: simple greetings
        if "hello" in msg or "hi" in msg:
            reply = self.greet()
        elif "recall" in msg or "remember" in msg:
            reply = self.recall()
        else:
            # Default fallback response
            reply = "I'm here to help you, Emmy."

        # Log chat
        self.chats.append({"user": message, "ai": reply})
        self.save_chats()
        return reply

    def save_chats(self) -> None:
        """Save chat history to encrypted file."""
        try:
            # Check if fernet is properly initialized
            if not hasattr(self, 'fernet') or self.fernet is None:
                logger.error("Error saving chats: Fernet not properly initialized")
                return
            
            data = json.dumps(self.chats).encode()
            encrypted = self.fernet.encrypt(data)
            with open(self.chat_file, "wb") as f:
                f.write(encrypted)
        except Exception as e:
            logger.error(f"Error saving chats: {e}")

    def load_chats(self) -> List[Dict[str, str]]:
        """
        Load chat history from encrypted file.
        
        Returns:
            List of chat messages
        """
        try:
            if os.path.exists(self.chat_file):
                with open(self.chat_file, "rb") as f:
                    encrypted = f.read()
                data = self.fernet.decrypt(encrypted)
                return json.loads(data.decode())
        except Exception as e:
            logger.error(f"Error loading chats: {e}")
        return []
