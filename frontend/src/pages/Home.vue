<template>
  <v-container fluid>
    <h1 class="mb-6">Dashboard</h1>

    <v-row>
      <!-- Card Product -->
      <v-col cols="12" md="6">
        <v-card elevation="4">
          <v-card-title>
            <v-icon class="mr-2" color="primary">mdi-package-variant</v-icon>
            Total Product
          </v-card-title>

          <v-card-text class="text-h3 text-center">
            {{ totalProduct }}
          </v-card-text>
        </v-card>
      </v-col>

      <!-- Card Category -->
      <v-col cols="12" md="6">
        <v-card elevation="4">
          <v-card-title>
            <v-icon class="mr-2" color="success">mdi-shape</v-icon>
            Total Category
          </v-card-title>

          <v-card-text class="text-h3 text-center">
            {{ totalCategory }}
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getCategories } from '../api/category'
import { getProducts } from '../api/product'

const totalProduct = ref(0)
const totalCategory = ref(0)

const fetchDashboardData = async () => {
  try {
    const resultCategories = await getCategories()
    const resultProducts = await getProducts()
    totalCategory.value = resultCategories.length
    totalProduct.value = resultProducts.length
  } catch (error) {
    console.error('Gagal mengambil data dashboard', error)
  }
}

onMounted(() => {
  fetchDashboardData()
})
</script>
