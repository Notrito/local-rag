import chromadb
from chromadb import Documents, EmbeddingFunction, Embeddings
from sentence_transformers import SentenceTransformer

class MyEmbeddingFunction(EmbeddingFunction):
    """
    Custom embedding function using SentenceTransformers
    Compatible con ChromaDB
    """
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        print(f"📥 Cargando modelo de embeddings: {model_name}")
        self.model = SentenceTransformer(model_name)
        print(f"✅ Modelo cargado. Dimensión: {self.model.get_sentence_embedding_dimension()}")
    
    def __call__(self, input: list[str]) -> list[list[float]]:
        """ChromaDB compatibility - embed multiple documents"""
        embeddings = self.model.encode(input, convert_to_numpy=True).tolist()
        return embeddings
    
    def embed_query(self, input: str | list[str]) -> list[float] | list[list[float]]:
        """
        Embed query - ChromaDB compatibility
        Returns single embedding for string, list of embeddings for list
        """
        if isinstance(input, str):
            # String único → embedding único (lista 1D)
            return self.model.encode([input], convert_to_numpy=True)[0].tolist()
        else:
            # Lista → lista de embeddings (lista 2D)
            return self.model.encode(input, convert_to_numpy=True).tolist()
    
    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        """Embed multiple documents - ChromaDB compatibility"""
        return self.model.encode(texts, convert_to_numpy=True).tolist()

class Db:
    def __init__(self, collection_name: str):
        self.client = chromadb.PersistentClient(path="data/chromadb")
        self.embedding_function = MyEmbeddingFunction()
        try:
            print(f"🔍 Intentando acceder a la colección '{collection_name}'...")
            print(self.client.list_collections())
            print(self.client.database)
            self.collection = self.client.get_collection(
                name=collection_name,
                embedding_function=self.embedding_function
            )
            if self.collection:
                print(f"✅ Colección '{collection_name}' cargada con éxito.")
            else:
                print(f"❌ No se pudo cargar la colección '{collection_name}'.")
                
        except:
            self.collection = None
            print(f"⚠️ Colección '{collection_name}' no encontrada.")
    
    def query_docs(self, texts: list[str], n_results: int = 3):
        if self.collection is None:
            print("❌ No hay colección disponible para realizar consultas.")
            return []
        results = self.collection.query(
            query_texts=texts,
            n_results=n_results
        )
        return results