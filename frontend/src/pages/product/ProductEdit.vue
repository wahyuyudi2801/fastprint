<template>
  <v-card class="pa-6" max-width="500">
    <v-card-title class="text-h6">
      Edit Produk
    </v-card-title>

    <v-card-text>
      <v-form @submit.prevent="handleSubmit">
        <v-text-field
          label="Nama Produk"
          v-model="form.nama_produk"
          required
          clearable
        />

        <v-text-field
          label="Harga"
          v-model="form.harga"
          type="number"
          required
          clearable
        />

        <v-select
          label="Kategori"
          :items="categories"
          item-title="nama_kategori"
          item-value="id_kategori"
          v-model="form.kategori"
          required
        />

        <v-select
          label="Status"
          :items="statuses"
          item-title="nama_status"
          item-value="id_status"
          v-model="form.status"
          required
        />

        <v-btn
          type="submit"
          color="primary"
          class="mt-4"
          block
          :loading="loading"
        >
          Update
        </v-btn>

        <v-btn
          type="button"
          color="secondary"
          class="mt-2"
          block
          @click="router.push('/product')"
        >
          Batal
        </v-btn>
      </v-form>
    </v-card-text>
  </v-card>
</template>

<script setup>
import { reactive, ref, onMounted } from "vue";
import { useRouter, useRoute } from "vue-router";
import { getCategories } from "../../api/category";
import { getStatus } from "../../api/status";
import { getProductById, updateProduct } from "../../api/product";

const router = useRouter();
const route = useRoute();
const loading = ref(false);

const productId = route.params.id;

const form = reactive({
  nama_produk: "",
  harga: "",
  kategori: null,
  status: null,
});

const categories = ref([]);
const statuses = ref([]);

/* Ambil kategori & status */
const fetchCategories = async () => {
  const result = await getCategories();
  categories.value = result;
};

const fetchStatus = async () => {
  const result = await getStatus();
  statuses.value = result;
};

/* Ambil data produk */
const fetchProduct = async () => {
  try {
    const result = await getProductById(productId);
    form.nama_produk = result.nama_produk;
    form.harga = result.harga;
    form.kategori = result.kategori;
    form.status = result.status;
  } catch (error) {
    console.error(error);
    alert("Gagal mengambil data produk");
    router.push("/product");
  }
};

onMounted(() => {
  fetchCategories();
  fetchStatus();
  fetchProduct();
});

/* Submit update */
const handleSubmit = async () => {
  loading.value = true;
  try {
    await updateProduct(productId, form);
    alert("Produk berhasil diperbarui");
    router.push("/product");
  } catch (error) {
    console.error(error);
    alert("Gagal memperbarui produk");
  } finally {
    loading.value = false;
  }
};
</script>
