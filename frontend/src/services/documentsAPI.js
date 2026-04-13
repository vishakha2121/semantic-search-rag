import api from './api'

export const documentsAPI = {
  getAll: async (skip = 0, limit = 100) => {
    return api.get('/documents/', { params: { skip, limit } })
  },
  
  upload: async (file) => {
    const formData = new FormData()
    formData.append('file', file)
    
    return api.post('/documents/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
      timeout: 60000 // 60 seconds for upload
    })
  },
  
  delete: async (id) => {
    return api.delete(`/documents/${id}`)
  }
}