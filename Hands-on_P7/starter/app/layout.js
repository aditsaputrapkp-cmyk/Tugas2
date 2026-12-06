import "./globals.css";
import { KrsProvider } from "../context/KrsContext";
import MenuAtas from "../components/MenuAtas";

export const metadata = { title: "KRS" };

export default function RootLayout({ children }) {
  return (
    <html lang="id">
      <body>
        <KrsProvider>
          <MenuAtas />
          {children}
        </KrsProvider>
      </body>
    </html>
  );
}
