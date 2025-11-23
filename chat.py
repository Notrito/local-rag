"""
Chat handler using Ollama API
"""
import ollama


class BaseChat:
    """
    Handles chat interactions with Ollama
    """
    def __init__(self, base_url: str = "http://localhost:11434"):
        """
        Initialize chat client
        
        Args:
            base_url: Ollama server URL
        """
        self.client = ollama.Client(host=base_url)
        print(f"✅ Chat client initialized: {base_url}")
    
    def generate_response(self, messages: list[dict], llm_model: str) -> str:
        """
        Generate a response from the LLM
        
        Args:
            messages: List of message dicts with 'role' and 'content'
                     Example: [{"role": "user", "content": "Hello"}]
            llm_model: Model name (e.g., "gemma3:1b")
            
        Returns:
            Generated response text
        """
        try:
            response = self.client.chat(
                model=llm_model,
                messages=messages
            )
            return response['message']['content']
        
        except Exception as e:
            print(f"❌ Error generating response: {e}")
            return f"Error: No pude generar una respuesta. {str(e)}"


# Test
if __name__ == "__main__":
    chat = BaseChat()
    
    messages = [
        {"role": "user", "content": "Di solo: Hola"}
    ]
    
    response = chat.generate_response(messages, "gemma3:1b")
    print(f"Respuesta: {response}")