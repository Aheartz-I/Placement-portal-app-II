<script setup>

import Navbar from "../../components/Navbar.vue";

import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import api from "../../api/axios";

const router = useRouter();

const company = ref({
    company_name: "",
    industry: "",
    location: "",
    website: "",
    hr_contact: ""
});

async function loadProfile() {

    const response = await api.get("/company/dashboard");

    company.value = {
        company_name: response.data.company_name,
        industry: response.data.industry,
        location: response.data.location,
        website: response.data.website,
        hr_contact: response.data.hr_contact
    };

}

async function saveProfile() {

    await api.put("/company/profile", company.value);

    alert("Profile updated successfully");

    router.push("/company/dashboard");

}

onMounted(loadProfile);

</script>


<template>

<Navbar />

<div class="container mt-5">

    <h2 class="mb-4">Edit Company Profile</h2>

    <div class="card">

        <div class="card-body">

            <div class="mb-3">
                <label class="form-label">Company Name</label>
                <input class="form-control" v-model="company.company_name">
            </div>

            <div class="mb-3">
                <label class="form-label">Industry</label>
                <input class="form-control" v-model="company.industry">
            </div>

            <div class="mb-3">
                <label class="form-label">Location</label>
                <input class="form-control" v-model="company.location">
            </div>

            <div class="mb-3">
                <label class="form-label">Website</label>
                <input class="form-control" v-model="company.website">
            </div>

            <div class="mb-4">
                <label class="form-label">HR Contact</label>
                <input class="form-control" v-model="company.hr_contact">
            </div>

            <button
                class="btn btn-primary"
                @click="saveProfile">

                Save Profile

            </button>

        </div>

    </div>

</div>

</template>