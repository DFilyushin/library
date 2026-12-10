import type {ChangeEvent} from 'react';
import {IconButton, InputBase, Paper} from '@mui/material';
import SearchIcon from '@mui/icons-material/Search';

interface Props {
    searchText: string;
    onClickFind: () => void;
    onChangeField: (event: ChangeEvent<HTMLInputElement>) => void;
    placeholder: string;
}

export default function FindLine({searchText, placeholder, onClickFind, onChangeField}: Props) {
    return (
        <Paper
            component="form"
            onSubmit={event => {
                event.preventDefault();
                onClickFind();
            }}
            sx={{p: 2, display: 'flex', alignItems: 'center', width: '100%'}}
        >
            <InputBase
                value={searchText}
                onChange={onChangeField}
                autoFocus
                placeholder={placeholder}
                slotProps={{input: {'aria-label': placeholder}}}
                sx={{color: 'inherit', width: '100%', bgcolor: 'common.white', '& input': {p: 1}}}
            />
            <IconButton type="submit" size="small" aria-label="Поиск">
                <SearchIcon />
            </IconButton>
        </Paper>
    );
}
