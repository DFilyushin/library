import { Link, useLocation } from 'react-router-dom';
import { AppBar, Box, Tab, Tabs, Toolbar } from '@mui/material';

import { Routes } from './Routes';

const sections = [
    {path: '/genres', label: 'Жанры'},
    {path: '/authors', label: 'Авторы'},
    {path: '/books', label: 'Книги'},
];

export default function App() {
    const {pathname} = useLocation();
    const route = '/' + pathname.split('/')[1];
    const selected = sections.find(section => section.path === route);

    return (
        <>
            <AppBar position="sticky">
                <Toolbar>
                    <Tabs value={selected?.path ?? false} textColor="inherit" indicatorColor="secondary">
                        {sections.map(({path, label}) => (
                            <Tab key={path} label={label} value={path} component={Link} to={path} />
                        ))}
                    </Tabs>
                </Toolbar>
            </AppBar>
            <Box sx={{mt: 4}}>
                <Routes />
            </Box>
        </>
    );
}
