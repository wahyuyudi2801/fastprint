<template>
  <v-card class="pa-6" max-width="500">
    <v-card-title class="text-h6">
      Edit Kategori
    </v-card-title>

    <v-card-text>
      <v-form @submit.prevent="handleSubmit">
        <v-text-field
          label="Nama Kategori"
          v-model="form.nama_kategori"
          required
          clearable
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
          class="mt-4"
          block
          :loading="loading"
          @click="router.push('/category')"
        >
          Batal
        </v-btn>
      </v-form>
    </v-card-text>
  </v-card>
</template>

<script setup>
import { reactive, onMounted, ref } from "vue";
import { useRoute, useRouter } from "vue-router";
import { getCategoryById, updateCategory } from "../../api/category";

const route = useRoute();
const router = useRouter();
const loading = ref(false);

const form = reactive({
  nama_kategori: "",
});

const categoryId = route.params.id;

/* Ambil data kategori */
const fetchCategory = async () => {
  try {
    const response = await getCategoryById(categoryId);

    form.nama_kategori = response.nama_kategori;
  } catch (error) {
    console.error(error);
    alert("Gagal mengambil data kategori");
    router.push("/category");
  }
};

onMounted(fetchCategory);

/* Submit update */
const handleSubmit = async () => {
  loading.value = true;
  try {
    await updateCategory(categoryId, form);
    alert("Kategori berhasil diperbarui");
    router.push("/category");
  } catch (error) {
    console.error(error);
    alert("Gagal memperbarui kategori");
  } finally {
    loading.value = false;
  }
};
</script>
