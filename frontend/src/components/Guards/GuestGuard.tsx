import type { ReactNode } from "react";
import { useAuth } from "../../context/AuthContext";
import { Navigate } from "react-router-dom";
import PageLoader from "../Loader/PageLoader";

interface Props {
    children: ReactNode
}

export const GuestGuard = ({ children }: Props) => {
    const { user, loading } = useAuth();

    if (loading) {
        return <PageLoader />
    }
    if (user) {
        return <Navigate to='/dashboard' replace />
    }
    return <>{children}</>
}