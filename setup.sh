


set -e  # Exit on error

echo "🚀 Setting up Semantic Search RAG Project"
echo "=========================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check prerequisites
check_prerequisites() {
    echo -e "\n${YELLOW}Checking prerequisites...${NC}"
    
    # Check Python
    if command -v python3 &>/dev/null; then
        echo "✅ Python 3 found: $(python3 --version)"
    else
        echo "❌ Python 3 not found. Please install Python 3.10+"
        exit 1
    fi
    
    # Check Node.js
    if command -v node &>/dev/null; then
        echo "✅ Node.js found: $(node --version)"
    else
        echo "❌ Node.js not found. Please install Node.js 18+"
        exit 1
    fi
    
    # Check PostgreSQL
    if command -v psql &>/dev/null; then
        echo "✅ PostgreSQL found"
    else
        echo "⚠️  PostgreSQL not found. Install for production, skip for testing"
    fi
}

# Setup backend
setup_backend() {
    echo -e "\n${YELLOW}Setting up backend...${NC}"
    
    cd backend
    
    # Create virtual environment
    if [ ! -d "venv" ]; then
        python3 -m venv venv
        echo "✅ Virtual environment created"
    fi
    
    # Activate virtual environment
    source venv/bin/activate
    
    # Install dependencies
    pip install --upgrade pip
    pip install -r requirements.txt
    echo "✅ Backend dependencies installed"
    
    # Create .env file if not exists
    if [ ! -f ".env" ]; then
        cat > .env << EOF
GEMINI_API_KEY=your_gemini_api_key_here
DATABASE_URL=postgresql://postgres:password@localhost:5432/semantic_search_db
FAISS_INDEX_PATH=app/data/faiss_indexes/index.faiss
EMBEDDINGS_PATH=app/data/embeddings/doc_embeddings.npy
DOCS_PATH=app/data/raw_documents/
EOF
        echo "✅ .env file created (edit with your API key)"
    fi
    
    # Create data directories
    mkdir -p app/data/raw_documents app/data/embeddings app/data/faiss_indexes
    
    cd ..
    echo "✅ Backend setup complete"
}

# Setup frontend
setup_frontend() {
    echo -e "\n${YELLOW}Setting up frontend...${NC}"
    
    cd frontend
    
    # Install dependencies
    npm install
    echo "✅ Frontend dependencies installed"
    
    # Create .env file
    if [ ! -f ".env" ]; then
        cat > .env << EOF
VITE_API_URL=http://localhost:8000/api/v1
EOF
        echo "✅ Frontend .env file created"
    fi
    
    cd ..
    echo "✅ Frontend setup complete"
}

# Setup database
setup_database() {
    echo -e "\n${YELLOW}Setting up database...${NC}"
    
    # Check if PostgreSQL is running
    if pg_isready &>/dev/null; then
        echo "PostgreSQL is running"
        
        # Create database if not exists
        PGPASSWORD=password psql -h localhost -U postgres -tc "SELECT 1 FROM pg_database WHERE datname = 'semantic_search_db'" | grep -q 1 || \
        PGPASSWORD=password psql -h localhost -U postgres -c "CREATE DATABASE semantic_search_db"
        
        # Run init script
        PGPASSWORD=password psql -h localhost -U postgres -d semantic_search_db -f database/init.sql
        echo "✅ Database initialized"
    else
        echo "⚠️  PostgreSQL not running. Skip database setup."
        echo "   For testing without DB, use: SQLite fallback in code"
    fi
}

# Generate sample data
generate_data() {
    echo -e "\n${YELLOW}Generating sample documents...${NC}"
    
    cd backend
    source venv/bin/activate
    
    # Generate 1000 sample docs for testing (not full 500K)
    python -c "
import sys
sys.path.append('.')
from app.utils.data_generator import generate_synthetic_documents
generate_synthetic_documents(1000, 'app/data/raw_documents/sample_docs.csv')
"
    echo "✅ Generated 1000 sample documents"
    cd ..
}

# Run tests
run_tests() {
    echo -e "\n${YELLOW}Running tests...${NC}"
    
    cd backend
    source venv/bin/activate
    
    # Run backend tests
    python -m pytest tests/backend/ -v --tb=short || true
    
    cd ../frontend
    npm test -- --passWithNoTests || true
    
    cd ..
    echo "✅ Tests completed"
}

# Print instructions
print_instructions() {
    echo -e "\n${GREEN}=========================================="
    echo "✅ Setup Complete!"
    echo "==========================================${NC}"
    
    echo -e "\n${YELLOW}Next Steps:${NC}"
    echo ""
    echo "1. Edit backend/.env and add your GEMINI_API_KEY"
    echo ""
    echo "2. Start the backend:"
    echo "   cd backend"
    echo "   source venv/bin/activate"
    echo "   python init_db.py"
    echo "   python load_500k_docs.py  # Or use sample data"
    echo "   uvicorn app.main:app --reload"
    echo ""
    echo "3. Start the frontend (new terminal):"
    echo "   cd frontend"
    echo "   npm run dev"
    echo ""
    echo "4. Open browser: http://localhost:5173"
    echo ""
    echo "5. Run evaluation:"
    echo "   cd backend"
    echo "   python run_evaluation.py"
    echo ""
    echo -e "${GREEN}Happy coding! 🚀${NC}"
}

# Main execution
main() {
    check_prerequisites
    setup_backend
    setup_frontend
    setup_database
    generate_data
    run_tests
    print_instructions
}

# Run main function
main