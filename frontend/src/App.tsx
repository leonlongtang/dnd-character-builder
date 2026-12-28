import { BrowserRouter, Navigate, NavLink, Route, Routes } from "react-router-dom";
import { useUser, UserProvider } from "./contexts/UserContext";
import CampaignsPage from "./pages/CampaignsPage";
import CharacterDetailPage from "./pages/CharacterDetailPage";
import CharacterEditPage from "./pages/CharacterEditPage";
import CharacterWizardPage from "./pages/CharacterWizardPage";
import ClassesPage from "./pages/ClassesPage";
import ClassPage from "./pages/ClassPage";
import EquipmentPage from "./pages/EquipmentPage";
import JoinCampaignPage from "./pages/JoinCampaignPage";
import SpellGalleryPage from "./pages/SpellGalleryPage";
import SpellsPage from "./pages/SpellsPage";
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
        path="/campaigns/join"
        element={
          <RequireUser>
            <JoinCampaignPage />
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
      <Route path="/characters/:characterId/equipment" element={<EquipmentPage />} />
      <Route path="/characters/:characterId/spells" element={<SpellsPage />} />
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
      <Route path="/classes/:key" element={<ClassPage />} />
      <Route path="/spells" element={<SpellGalleryPage />} />
      <Route path="/" element={<Navigate to="/campaigns" replace />} />
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}

const navLink = ({ isActive }: { isActive: boolean }) =>
  `flex h-9 items-center rounded-lg px-3 text-sm ${isActive ? "bg-raised text-ink" : "text-sub hover:text-ink"}`;

export default function App() {
  return (
    <div className="min-h-screen">
      <UserProvider>
        <BrowserRouter>
          <nav className="flex h-14 items-center gap-1 border-b border-line bg-side px-4">
            <NavLink to="/campaigns" className={navLink}>
              Campaigns
            </NavLink>
            <NavLink to="/classes" className={navLink}>
              D&D Classes
            </NavLink>
            <NavLink to="/spells" className={navLink}>
              Spells
            </NavLink>
          </nav>
          <main className="px-4 py-8 sm:px-6">
            <AppRoutes />
          </main>
        </BrowserRouter>
      </UserProvider>
    </div>
  );
}
