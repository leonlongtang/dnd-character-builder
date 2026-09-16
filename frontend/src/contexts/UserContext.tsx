import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useState,
} from "react";
import { postUsers, setUserId } from "../lib/api";

const STORAGE_KEY = "dnd_user_id";

type UserContextType = {
  userId: string | null;
  username: string | null;
  setUser: (username: string) => Promise<void>;
  clearUser: () => void;
};

const UserContext = createContext<UserContextType | null>(null);

export function UserProvider({ children }: { children: React.ReactNode }) {
  const [userId, setUserIdState] = useState<string | null>(() =>
    localStorage.getItem(STORAGE_KEY)
  );
  const [username, setUsernameState] = useState<string | null>(() =>
    localStorage.getItem("dnd_username")
  );

  useEffect(() => {
    setUserId(userId);
  }, [userId]);

  const setUser = useCallback(async (name: string) => {
    const data = await postUsers(name.trim());
    setUserIdState(data.id);
    setUsernameState(data.username);
    localStorage.setItem(STORAGE_KEY, data.id);
    localStorage.setItem("dnd_username", data.username);
  }, []);

  const clearUser = useCallback(() => {
    setUserIdState(null);
    setUsernameState(null);
    setUserId(null);
    localStorage.removeItem(STORAGE_KEY);
    localStorage.removeItem("dnd_username");
  }, []);

  return (
    <UserContext.Provider value={{ userId, username, setUser, clearUser }}>
      {children}
    </UserContext.Provider>
  );
}

export function useUser() {
  const ctx = useContext(UserContext);
  if (!ctx) throw new Error("useUser must be used within UserProvider");
  return ctx;
}
