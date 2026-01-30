<template>
  <v-card class="pa-6" max-width="500">
    <v-card-title class="text-h6">
      Buat Produk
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
          Simpan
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
import { useRouter } from "vue-router";
import { getCategories } from "../../api/category";
import { createProduct } from "../../api/product";
import { getStatus } from "../../api/status";

const router = useRouter();
const loading = ref(false);

const form = reactive({
  nama_produk: "",
  harga: "",
  kategori: null,
  status: null,
});

const categories = ref([]);
const statuses = ref([]);

const fetchCategories = async () => {
  try {
    const result = await getCategories();
    categories.value = result
  } catch (error) {
    console.error(error);
    alert("Gagal mengambil data kategori");
  }
};

const fetchStatus = async () => {
  try {
    const result = await getStatus();
    statuses.value = result
  } catch (error) {
    console.error(error);
    alert("Gagal mengambil data status");
  }
}

onMounted(() => {
  fetchCategories();
  fetchStatus();
});

const handleSubmit = async () => {
  loading.value = true;
  try {
    await createProduct(form);
    alert("Produk berhasil ditambahkan");
    router.push("/product");
  } catch (error) {
    console.error(error);
    alert("Gagal menambahkan produk");
  } finally {
    loading.value = false;
  }
};
</script>
