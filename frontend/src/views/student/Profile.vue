<script setup>

import Navbar from "../../components/Navbar.vue";

import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import api from "../../api/axios";

const router = useRouter();

const student = ref({

    full_name: "",

    branch: "",

    cgpa: "",

    skills: ""

});

const resume = ref(null)

async function loadProfile(){

    const response = await api.get("/student/dashboard");

    student.value.full_name = response.data.student_name;

    student.value.branch = response.data.branch;

    student.value.cgpa = response.data.cgpa;

    student.value.skills = response.data.skills;

}


function selectResume(event) {

    resume.value = event.target.files[0]

}

async function saveProfile() {

    const formData = new FormData()

    formData.append("full_name", student.value.full_name)

    formData.append("branch", student.value.branch)

    formData.append("cgpa", student.value.cgpa)

    formData.append("skills", student.value.skills)

    if (resume.value) {

        formData.append("resume", resume.value)

    }

    await api.put(
        "/student/profile",
        formData,
        {
            headers: {
                "Content-Type": "multipart/form-data"
            }
        }
    )

    alert("Profile updated successfully")

    router.push("/student/dashboard")

}

onMounted(loadProfile);

</script>

<template>

<Navbar />

<div class="container mt-5">

    <h2 class="mb-4">Edit Profile</h2>

    <button
    class="btn btn-secondary mb-3"
    @click="router.push('/student/dashboard')">

    Back to Dashboard

    </button>

    <div class="card">

        <div class="card-body">

            <div class="mb-3">

                <label class="form-label">Full Name</label>

                <input
                    class="form-control"
                    v-model="student.full_name">

            </div>


            <div class="mb-3">

                <label class="form-label">Branch</label>

                <input
                    class="form-control"
                    v-model="student.branch">

            </div>


            <div class="mb-3">

                <label class="form-label">CGPA</label>

                <input
                    type="number"
                    step="0.01"
                    class="form-control"
                    v-model="student.cgpa">

            </div>


            <div class="mb-4">

                <label class="form-label">Skills</label>

                <textarea
                    class="form-control"
                    rows="4"
                    v-model="student.skills">
                </textarea>

            </div>


            <div class="mb-4">

                <label class="form-label">

                    Resume (PDF)

                </label>

                <input
                    type="file"
                    class="form-control"
                    accept=".pdf"
                    @change="selectResume"
                >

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