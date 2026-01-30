import axios from "axios";
const api_url = import.meta.env.VITE_API_URL;

export const getProducts = async (status = undefined) => {
  try {
    const endpoint = api_url + (status ? "/product?status=" + status : "/product");

    const response = await axios.get(endpoint);
    return response.data;
  } catch (error) {
    console.error(error);
    return false;
  }
};

export const createProduct = async (form) => {
  try {
    const response = await axios.post(api_url + "/product", form);
    return response.data;
  } catch (error) {
    console.error(error);
    return false;
  }
};

export const getProductById = async (id) => {
  try {
    const response = await axios.get(api_url + "/product/" + id);
    return response.data;
  } catch (error) {
    console.error(error);
    return false;
  }
};

export const updateProduct = async (id, form) => {
  try {
    const response = await axios.put(api_url + "/product/" + id, form);
    return response.data;
  } catch (error) {
    console.error(error);
    return false;
  }
};

export const deleteProduct = async (id) => {
  try {
    await axios.delete(api_url + "/product/" + id);
    return true;
  } catch (error) {
    console.error(error);
    return false;
  }
};
