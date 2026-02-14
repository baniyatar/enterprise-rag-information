import axios from "axios";

function Upload() {
  const handleUpload = async (e) => {
    const formData = new FormData();
    formData.append("file", e.target.files[0]);

    await axios.post("http://localhost:8000/docs/upload", formData);
    alert("Uploaded!");
  };

  return <input type="file" onChange={handleUpload} />;
}

export default Upload;