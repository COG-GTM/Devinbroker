"use client";

import React, { createContext, useContext } from "react";
import type { DashboardData, SelectedEntity } from "@/types/dashboard";

interface DashboardDataContextValue {
    data: DashboardData;
    selectedEntity: SelectedEntity | null;
    setSelectedEntity: (entity: SelectedEntity | null) => void;
}

const DashboardDataContext = createContext<DashboardDataContextValue | null>(null);

export function DashboardDataProvider({
    data,
    selectedEntity,
    setSelectedEntity,
    children,
}: DashboardDataContextValue & { children: React.ReactNode }) {
    return (
        <DashboardDataContext.Provider value={{ data, selectedEntity, setSelectedEntity }}>
            {children}
        </DashboardDataContext.Provider>
    );
}

export function useDashboardData(): DashboardDataContextValue {
    const ctx = useContext(DashboardDataContext);
    if (!ctx) throw new Error("useDashboardData must be used within DashboardDataProvider");
    return ctx;
}
