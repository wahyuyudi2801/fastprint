<template>
  <v-data-table :headers="headers" :items="products">
    <template v-slot:top>
      <v-toolbar flat density="comfortable">
        <!-- Title -->
        <v-toolbar-title class="d-flex align-center ga-2">
          <v-icon
            color="primary"
            icon="mdi-package-variant-closed"
            size="small"
          />
          <span class="text-subtitle-1 font-weight-medium"> Produk </span>
        </v-toolbar-title>

        <v-spacer />

        <!-- Filter Status -->
        <v-select
          v-model="selectedStatus"
          class="me-3"
          variant="outlined"
          density="compact"
          label="Status"
          :items="statuses"
          item-title="nama_status"
          item-value="id_status"
          clearable
          hide-details
          style="max-width: 200px"
        />

        <!-- Add Button -->
        <v-btn
          color="primary"
          prepend-icon="mdi-plus"
          rounded="lg"
          @click="create()"
        >
          Tambah
        </v-btn>
      </v-toolbar>
    </template>

    <template v-slot:item.harga="{ item }">
      {{ formatRupiah(item.harga) }}
    </template>

    <template v-slot:item.nama_status="{ item }">
      <v-chip color="gray" size="small">
        {{ item.nama_status }}
      </v-chip>
    </template>

    <template v-slot:item.actions="{ item }">
      <div class="d-flex ga-2 justify-end">
        <v-icon
          color="medium-emphasis"
          icon="mdi-pencil"
          size="small"
          @click="edit(item.id_produk)"
        ></v-icon>

        <v-icon
          color="medium-emphasis"
          icon="mdi-delete"
          size="small"
          @click="remove(item.id_produk)"
        ></v-icon>
      </div>
    </template>
  </v-data-table>
</template>

<script setup>
import { onMounted, ref, watch } from "vue";
import { getProducts, deleteProduct } from "../../api/product.js";
import { useRouter } from "vue-router";
import { getStatus } from "../../api/status.js";

const formatRupiah = (value) => {
  return new Intl.NumberFormat("id-ID", {
    style: "currency",
    currency: "IDR",
    minimumFractionDigits: 0,
  }).format(value);
};

const products = ref([]);
const statuses = ref([]);
const selectedStatus = ref(1);
const headers = [
  { title: "No", key: "no", align: "start" },
  { title: "Nama Produk", key: "nama_produk" },
  { title: "Harga", key: "harga" },
  { title: "Kategori", key: "nama_kategori" },
  { title: "Status", key: "nama_status" },
  { title: "Actions", key: "actions", align: "end", sortable: false },
];

const error = ref(null);
const router = useRouter();

const create = () => {
  router.push("/product/create");
};
const edit = (id) => {
  router.push(`/product/${id}/edit`);
};
const remove = async (id) => {
  if (confirm("Apakah anda yakin ingin menghapus data ini?")) {
    const result = await deleteProduct(id);
    if (result) {
      alert("Data berhasil dihapus");
      fetchData();
    } else {
      alert("Data gagal dihapus");
    }
  }
};

watch(selectedStatus, () => {
  fetchData();
})
onMounted(() => {
  fetchData();
  fetchStatus();
});

async function fetchStatus() {
  const result = await getStatus();
  statuses.value = result;
}

async function fetchData() {
  try {
    const data = [];
    const result = await getProducts(selectedStatus.value);
    result.forEach((item, index) => {
      data.push({
        no: ++index,
        harga: item.harga,
        id_produk: item.id_produk,
        kategori: item.kategori,
        nama_kategori: item.nama_kategori,
        nama_produk: item.nama_produk,
        nama_status: item.nama_status,
        status: item.status,
      });
    });
    products.value = data;
  } catch (err) {
    error.value = err.toString();
  }
}
</script>
