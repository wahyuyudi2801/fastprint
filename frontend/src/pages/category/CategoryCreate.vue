<template>
  <v-card class="pa-6" max-width="500">
    <v-card-title class="text-h6"> Buat Kategori </v-card-title>

    <v-card-text>
      <v-form @submit.prevent="handleSubmit">
        <v-text-field
          label="Nama Kategori"
          v-model="form.nama_kategori"
          required
          clearable
        />

        <v-btn type="submit" color="primary" class="mt-4" block> Simpan </v-btn>
        <v-btn
          type="button"
          color="secondary"
          class="mt-4"
          block
          @click="router.push('/category')"
        >
          Batal
        </v-btn>
      </v-form>
    </v-card-text>
  </v-card>
</template>

<script setup>
import { reactive } from "vue";
import { createCategory } from "../../api/category";
import { useRouter } from "vue-router";

const router = useRouter();

const form = reactive({
  nama_kategori: "",
});

const handleSubmit = async () => {
  try {
    await createCategory(form);

    alert("Kategori berhasil ditambahkan");

    // reset form
    form.nama_kategori = "";

    router.push("/category");
  } catch (error) {
    console.error(error);
    alert("Gagal menambahkan kategori");
  }
};
</script>
