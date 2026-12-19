## Project 2 – QR Code Generator

Creates a PNG QR code from text, a website URL, or contact information. It allows the user to set:

- Output filename
- Foreground and background colors
- Box size (image resolution)
- Border width
- Error-correction level

### Run

```bash
python project_2_qr_generator/qr_generator.py
```

Follow the prompts. The generated PNG is saved in the `generated_qr` directory.

## Repository structure

```text
Trainlyze_Python_Task_1/
├── project_1_file_organizer/
│   └── file_organizer.py
├── project_2_qr_generator/
│   └── qr_generator.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Testing checklist

- [ ] Run the file organizer on a test folder containing different file types.
- [ ] Confirm that category folders are created and files are moved.
- [ ] Test duplicate filenames to confirm existing files are not overwritten.
- [ ] Generate a QR code and scan it with a phone.
- [ ] Confirm the PNG is saved in `generated_qr`.