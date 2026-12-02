import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import { useUser, UserProvider } from "./contexts/UserContext";
import CampaignsPage from "./pages/CampaignsPage";
import CharacterDetailPage from "./pages/CharacterDetailPage";
import CharacterEditPage from "./pages/CharacterEditPage";
import CharacterWizardPage from "./pages/CharacterWizardPage";
import ClassesPage from "./pages/ClassesPage";
import LoginPage from "./pages/LoginPage";
import LevelUpPage from "./pages/LevelUpPage";
import LobbyPage from "./pages/LobbyPage";
import MethodSelectPage from "./pages/MethodSelectPage";

function RequireUser({ children }: { children: React.ReactNode }) {
  const { userId } = useUser();
  if (!userId) return <Navigate to="/login" replace />;
  return <>{children}</>;
}

function AppRoutes() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route
        path="/campaigns"
        element={
          <RequireUser>
            <CampaignsPage />
          </RequireUser>
        }
      />
      <Route
        path="/campaigns/:campaignId/lobby"
        element={
          <RequireUser>
            <LobbyPage />
          </RequireUser>
        }
      />
      <Route
        path="/campaigns/:campaignId/characters/new"
        element={
          <RequireUser>
            <MethodSelectPage />
          </RequireUser>
        }
      />
      <Route
        path="/campaigns/:campaignId/characters/new/step/:step"
        element={
          <RequireUser>
            <CharacterWizardPage />
          </RequireUser>
        }
      />
      <Route path="/characters/:characterId" element={<CharacterDetailPage />} />
      <Route
        path="/characters/:characterId/edit"
        element={
          <RequireUser>
            <CharacterEditPage />
          </RequireUser>
        }
      />
      <Route
        path="/characters/:characterId/level-up"
        element={
          <RequireUser>
            <LevelUpPage />
          </RequireUser>
        }
      />
      <Route path="/classes" element={<ClassesPage />} />
      <Route path="/" element={<Navigate to="/campaigns" replace />} />
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}

export default function App() {
  return (
    <div className="min-h-screen bg-stone-100 text-stone-900">
      <UserProvider>
        <BrowserRouter>
          <nav className="border-b border-stone-300 bg-stone-200 px-4 py-2 flex gap-4 items-center">
            <a href="/campaigns" className="font-medium hover:underline">
              Campaigns
            </a>
            <a href="/classes" className="text-stone-600 hover:underline text-sm">
              D&D Classes
            </a>
          </nav>
          <main className="p-4">
            <AppRoutes />
          </main>
        </BrowserRouter>
      </UserProvider>
    </div>
  );
}
