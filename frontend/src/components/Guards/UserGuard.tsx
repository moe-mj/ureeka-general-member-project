import type { ReactNode } from "react";
import { useAuth } from "../../context/AuthContext";
import { Navigate } from "react-router-dom";
import PageLoader from "../Loader/PageLoader";

export const UserGuard = ({ children }: { children: ReactNode }) => {
    const { user, loading } = useAuth();

    if (loading) {
        return <PageLoader />
    }
    if (!user) {
        return <Navigate to='/' replace />
    }
    return <>{children}</>
}