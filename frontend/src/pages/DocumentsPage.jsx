import { useState, useEffect } from 'react'
import { Upload, FileText, Trash2, Loader2 } from 'lucide-react'
import { documentsAPI } from '../services/documentsAPI'
import toast from 'react-hot-toast'

export const DocumentsPage = () => {
  const [documents, setDocuments] = useState([])
  const [loading, setLoading] = useState(true)
  const [uploading, setUploading] = useState(false)
  
  useEffect(() => {
    loadDocuments()
  }, [])
  
  const loadDocuments = async () => {
    try {
      const docs = await documentsAPI.getAll()
      setDocuments(docs)
    } catch (error) {
      toast.error('Failed to load documents')
    } finally {
      setLoading(false)
    }
  }
  
  const handleUpload = async (event) => {
    const file = event.target.files[0]
    if (!file) return
    
    setUploading(true)
    try {
      await documentsAPI.upload(file)
      toast.success('Documents uploaded successfully')
      loadDocuments()
    } catch (error) {
      toast.error('Upload failed')
    } finally {
      setUploading(false)
    }
  }
  
  const handleDelete = async (id) => {
    try {
      await documentsAPI.delete(id)
      toast.success('Document deleted')
      loadDocuments()
    } catch (error) {
      toast.error('Delete failed')
    }
  }
  
  if (loading) {
    return <div className="text-center py-12">Loading documents...</div>
  }
  
  return (
    <div className="max-w-6xl mx-auto">
      <div className="bg-gradient-to-r from-primary-600 to-secondary-600 rounded-2xl p-8 mb-8 text-white">
        <h1 className="text-3xl font-bold mb-2">Document Management</h1>
        <p className="text-white/90">Manage your 500K document corpus</p>
      </div>
      
      <div className="card p-6 mb-8">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-xl font-semibold mb-2">Upload Documents</h2>
            <p className="text-gray-600 text-sm">Support CSV or JSON format</p>
          </div>
          
          <label className="btn-primary cursor-pointer flex items-center space-x-2">
            {uploading ? (
              <Loader2 className="h-5 w-5 animate-spin" />
            ) : (
              <Upload className="h-5 w-5" />
            )}
            <span>{uploading ? 'Uploading...' : 'Upload File'}</span>
            <input
              type="file"
              accept=".csv,.json"
              onChange={handleUpload}
              className="hidden"
              disabled={uploading}
            />
          </label>
        </div>
      </div>
      
      <div className="card p-6">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-xl font-semibold">Documents ({documents.length})</h2>
        </div>
        
        <div className="space-y-3">
          {documents.slice(0, 100).map(doc => (
            <div key={doc.id} className="flex items-center justify-between p-4 border rounded-lg hover:bg-gray-50">
              <div className="flex items-center space-x-3">
                <FileText className="h-5 w-5 text-gray-500" />
                <div>
                  <p className="font-medium">{doc.title}</p>
                  <p className="text-sm text-gray-500">Category: {doc.category}</p>
                </div>
              </div>
              
              <button
                onClick={() => handleDelete(doc.id)}
                className="p-2 hover:bg-red-100 rounded-lg transition-colors"
              >
                <Trash2 className="h-4 w-4 text-red-500" />
              </button>
            </div>
          ))}
        </div>
        
        {documents.length > 100 && (
          <p className="text-center text-gray-500 mt-4">
            Showing first 100 of {documents.length} documents
          </p>
        )}
      </div>
    </div>
  )
}