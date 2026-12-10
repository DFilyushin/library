import { createRoot } from 'react-dom/client';
import { HashRouter } from 'react-router-dom';
import { createTheme, CssBaseline, ThemeProvider } from '@mui/material';
import { indigo, pink } from '@mui/material/colors';

import App from './components/App/App';

const theme = createTheme({
    palette: {
        primary: {main: indigo[500]},
        secondary: {main: pink.A400},
    },
    breakpoints: {
        values: {xs: 0, sm: 600, md: 960, lg: 1280, xl: 1920},
    },
});

createRoot(document.getElementById('root')!).render(
    <ThemeProvider theme={theme}>
        <CssBaseline />
        <HashRouter>
            <App />
        </HashRouter>
    </ThemeProvider>
);

if ('serviceWorker' in navigator) {
    navigator.serviceWorker.getRegistration()
        .then(registration => registration?.unregister())
        .catch(() => undefined);
}
