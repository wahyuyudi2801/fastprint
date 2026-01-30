<template>
  <v-data-table :headers="headers" :items="categories">
    <template v-slot:top>
      <v-toolbar flat>
        <v-toolbar-title>
          <v-icon
            color="medium-emphasis"
            icon="mdi-shape"
            size="x-small"
            start
          ></v-icon>

          Kategori
        </v-toolbar-title>

        <v-btn
          class="me-2"
          prepend-icon="mdi-plus"
          rounded="lg"
          text="Tambah Kategori"
          border
          @click="create()"
        ></v-btn>
      </v-toolbar>
    </template>

    <template v-slot:item.actions="{ item }">
      <div class="d-flex ga-2 justify-end">
        <v-icon
          color="medium-emphasis"
          icon="mdi-pencil"
          size="small"
          @click="edit(item.id_kategori)"
        ></v-icon>

        <v-icon
          color="medium-emphasis"
          icon="mdi-delete"
          size="small"
          @click="remove(item.id_kategori)"
        ></v-icon>
      </div>
    </template>
  </v-data-table>
</template>

<script setup>
import { onMounted, ref } from "vue";
import { getCategories, deleteCategory } from "../../api/category.js";
import { useRouter } from "vue-router";

const categories = ref([]);
const headers = [
  { title: "No", key: "no", align: "start" },
  { title: "Nama Kategori", key: "nama_kategori" },
  { title: "Actions", key: "actions", align: "end", sortable: false },
];
const error = ref(null);
const router = useRouter();


const create = () => {
  router.push('/category/create')
}
const edit = (id) => {
  router.push(`/category/${id}/edit`)
}
const remove = async (id) => {
  if (confirm("Apakah anda yakin ingin menghapus data ini?")) {
    const result = await deleteCategory(id);
    if (result) {
      alert("Data berhasil dihapus");
      fetchData();
    } else {
      alert("Data gagal dihapus");
    }
  }
}

onMounted(() => {
  fetchData();
});

async function fetchData() {
  try {
    const data = [];
    const result = await getCategories();
    result.forEach((item, index) => {
      data.push({
        no: ++index,
        id_kategori: item.id_kategori,
        nama_kategori: item.nama_kategori,
      });
    });
    categories.value = data;
  } catch (err) {
    error.value = err.toString();
  }
}
</script>
