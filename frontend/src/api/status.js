import axios from "axios"
const api_url = import.meta.env.VITE_API_URL

export const getStatus = async () => {
    try {
        const response = await axios.get(api_url + '/status')
        return response.data
    } catch (error) {
        console.error(error)
        return false
    }
}