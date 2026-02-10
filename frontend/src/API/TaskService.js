import axios from "axios";

componentDidMount() {
    axios.get('http://127.0.0.1:8000/api/chapter')
        .then(response => {
            const chapter = response.data
                this.setState(
                {
                    'chapter': chapter
                }
            )
        }).catch(error => console.log(error))
}
