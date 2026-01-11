import {Component} from 'react'
import axios from 'axios'

import './index.css'

class QuizHome extends Component {
  state = {url: '', quizData: null}

  urlEntered = event => {
    this.setState({url: event.target.value})
  }

  submittedUrl = async event => {
    const {url} = this.state
    console.log(url)
    event.preventDefault()
    const response = await axios.post(
      `http://localhost:8000/generate?url=${encodeURIComponent(url)}`,
    )

    this.setState({quizData: response.data})
  }

  render() {
    const {url} = this.state

    return (
      <div className="mainContainerHome">
        <h1>Wiki Quiz Application</h1>
        <input
          value={url}
          onChange={this.urlEntered}
          type="input"
          className="UrlInput"
        />
        <form onSubmit={this.submittedUrl}>
          <button
            type="submit"
            placeholder="Enter URL"
            className="submitButton"
          >
            Generate Quiz
          </button>
        </form>
      </div>
    )
  }
}
export default QuizHome
