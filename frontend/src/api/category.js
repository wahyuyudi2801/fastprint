import axios from "axios"
const api_url = import.meta.env.VITE_API_URL

export const getCategories = async () => {
    try {
        const response = await axios.get(api_url + '/category')
        return response.data
    } catch (error) {
        console.error(error)
        return false
    }
}

export const createCategory = async (form) => {
    try {
        const response = await axios.post(api_url + '/category', form)
        return response.data
    } catch (error) {
        console.error(error)
        return false
    }
}

export const getCategoryById = async (id) => {
    try {
        const response = await axios.get(api_url + '/category/' + id)
        return response.data
    } catch (error) {
        console.error(error)
        return false
    }
}

export const updateCategory = async (id, form) => {
    try {
        const response = await axios.put(api_url + '/category/' + id, form)
        return response.data
    } catch (error) {
        console.error(error)
        return false
    }
}

export const deleteCategory = async (id) => {
    try {
        await axios.delete(api_url + '/category/' + id)
        return true
    } catch (error) {
        console.error(error)
        return false
    }
}