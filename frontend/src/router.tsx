import { lazy, Suspense } from "react";
import { createBrowserRouter, Navigate, Outlet, ScrollRestoration } from "react-router-dom";
import Login from "./pages/Login Page/Login";
import Register from "./pages/Register Page/Register";
import AuthLayout from "./components/Auth/AuthLayout";
import { loadDashboard, loadLessonPage } from "./lazyPages";
import PageLoader from "./components/Loader/PageLoader";
import { GuestGuard } from "./components/Guards/GuestGuard";
import { UserGuard } from "./components/Guards/UserGuard";

const Dashboard = lazy(loadDashboard);
const ModulePage = lazy(loadLessonPage);

// Start on the page's code while the session is still being checked.
if (window.location.pathname.startsWith("/module/")) loadLessonPage();
else if (window.location.pathname === "/dashboard") loadDashboard();

export const routes = [
  {
    element: (<><ScrollRestoration /><Outlet /></>),
    children: [
      {
        element: (<GuestGuard><AuthLayout /></GuestGuard>),
        children: [
          { path: "/", element: <Login /> },
          { path: "/register", element: <Register /> },
        ],
      },
      { path: "/dashboard", element: (<UserGuard><Suspense fallback={<PageLoader />}><Dashboard /></Suspense></UserGuard>) },
      { path: "/module/:moduleId", element: (<UserGuard><Suspense fallback={<PageLoader />}><ModulePage /></Suspense></UserGuard>) },
      { path: "*", element: <Navigate to="/dashboard" /> }
    ],
  },
];

const router = createBrowserRouter(routes);
export default router;
