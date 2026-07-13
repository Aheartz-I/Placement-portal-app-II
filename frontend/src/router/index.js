import { createRouter, createWebHistory } from "vue-router";

import LoginView from "../views/LoginView.vue";
import RegisterView from "../views/RegisterView.vue";

import AdminDashboard from "../views/admin/Dashboard.vue";
import CompanyDashboard from "../views/company/Dashboard.vue";
import StudentDashboard from "../views/student/Dashboard.vue";

import HomeView from "../views/HomeView.vue";

import CreateDrive from "../views/company/CreateDrive.vue";

import CompanyApplications from "../views/company/Applications.vue";

import StudentProfile from "../views/student/Profile.vue";

import CompanyProfile from "../views/company/Profile.vue";

const routes = [

    {
        path: "/",
        component: HomeView
    },

    {
        path: "/login",
        component: LoginView
    },

    {
        path: "/register",
        component: RegisterView
    },

    {
        path: "/admin/dashboard",
        component: AdminDashboard
    },

    {
        path: "/company/dashboard",
        component: CompanyDashboard
    },

    {
        path: "/student/dashboard",
        component: StudentDashboard
    },

    {
    path: "/company/create-drive",
    component: CreateDrive
    },

    {
    path: "/company/applications/:jobId",
    component: CompanyApplications
    },

    {
    path: "/student/profile",
    component: StudentProfile
    },

    {
    path: "/company/profile",
    component: CompanyProfile
    },


];

const router = createRouter({

    history: createWebHistory(),

    routes

});


console.log(router.getRoutes());

export default router;