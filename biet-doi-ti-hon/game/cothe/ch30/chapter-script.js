// Chào Ngày Mới Khoẻ Mạnh
export const CHAPTER_SCRIPT = {
 "n": 30,
 "id": "cothe-ch30",
 "v": 3,
 "icon": "🌅",
 "cast": [
  "lichnho",
  "minh",
  "may",
  "nhim",
  "bap"
 ],
 "props": {
  "event1": {
   "model": "lich",
   "zone": "a",
   "at": [
    -11.96,
    0.4,
    -0.66
   ],
   "scale": 0.69,
   "rot": [
    0,
    -12,
    0
   ],
   "hidden": true
  },
  "ship1": {
   "model": "tau",
   "zone": "a",
   "at": [
    -13.56,
    1.39,
    -1.15
   ],
   "scale": 1.08,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  },
  "event2": {
   "model": "lich",
   "zone": "b",
   "at": [
    -1.29,
    0.38,
    -0.72
   ],
   "scale": 1.12,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  },
  "event3": {
   "model": "bong",
   "zone": "b",
   "at": [
    2.41,
    0.38,
    -0.72
   ],
   "scale": 1.04,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  },
  "event4": {
   "model": "sohon",
   "zone": "c",
   "at": [
    12.56,
    0.38,
    -0.72
   ],
   "scale": 1.06,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  },
  "event5": {
   "model": "sohon",
   "zone": "a",
   "at": [
    -11.96,
    0.4,
    -0.66
   ],
   "scale": 0.59,
   "rot": [
    0,
    -12,
    0
   ],
   "hidden": true
  },
  "ship5": {
   "model": "tau",
   "zone": "a",
   "at": [
    -9.73,
    1.8,
    -1.08
   ],
   "scale": 0.77,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  }
 },
 "dress": [],
 "scenes": [
  {
   "zone": "a",
   "title": "Bình minh trên biển",
   "light": "morning",
   "travelMs": 5300,
   "camera": {
    "target": [
     -11.99,
     1.07,
     -0.53
    ],
    "dist": 6.07,
    "yaw": -5,
    "pitch": 6,
    "fov": 41
   },
   "close": {
    "target": [
     -11.99,
     1.07,
     -0.53
    ],
    "dist": 5.12,
    "yaw": -5,
    "pitch": 6,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": -12.94,
     "z": 0.09,
     "yaw": 44,
     "y": 0
    },
    "lichnho": {
     "x": -13.82,
     "z": -0.52,
     "yaw": 49,
     "y": 0
    },
    "sao": {
     "x": -12.46,
     "z": -0.58,
     "yaw": 19,
     "y": 1.35
    },
    "minh": {
     "x": -10.96,
     "z": -0.08,
     "yaw": -45,
     "y": 0
    },
    "may": {
     "x": -10.09,
     "z": -0.78,
     "yaw": -45,
     "y": 0
    }
   },
   "setup": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ],
    [
     "show",
     "event1"
    ],
    [
     "hold",
     "minh",
     "event1",
     {
      "offset": [
       0,
       0.025,
       0.263
      ]
     }
    ]
   ],
   "cham": [
    {
     "goc": "t1.c1",
     "at": "sao",
     "d": [
      0,
      0.24,
      0
     ]
    },
    {
     "goc": "t1.c2",
     "at": "minh",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t1.c3",
     "at": "may",
     "d": [
      0,
      0.55,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t1.l1",
     "do": [
      [
       "face",
       "com",
       [
        -11,
        -0.04
       ]
      ]
     ]
    },
    {
     "goc": "t1.l2",
     "do": [
      [
       "glow",
       "event1",
       0.37,
       550,
       0
      ]
     ],
     "focus": {
      "target": [
       -11.92,
       0.71,
       -0.53
      ],
      "dist": 3.45,
      "yaw": 10,
      "pitch": 10,
      "fov": 41
     }
    },
    {
     "goc": "t1.l3",
     "do": [
      [
       "pose",
       "minh",
       "wave",
       [
        -12.64,
        0.86
       ],
       true
      ],
      [
       "walk",
       "com",
       [
        -12.56,
        0.21
       ],
       [
        -11,
        1.8
       ],
       1.38,
       "pointAt"
      ]
     ],
     "focus": {
      "target": [
       -11.3032,
       0.72,
       -0.18
      ],
      "dist": 3.17,
      "yaw": 7,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t1.l4",
     "do": [
      [
       "pose",
       "may",
       "wave",
       [
        -12.64,
        0.86
       ],
       true
      ]
     ]
    },
    {
     "goc": "t1.l5",
     "do": [
      [
       "pose",
       "lichnho",
       "wave",
       [
        -12.64,
        0.86
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -13.2194,
       0.72,
       -0.62
      ],
      "dist": 3.17,
      "yaw": 7,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t1.l6",
     "do": [
      [
       "pose",
       "com",
       "wave",
       [
        -11.01,
        0.86
       ],
       true
      ],
      [
       "show",
       "ship1"
      ],
      [
       "put",
       "ship1",
       [
        -8.25,
        1.06,
        -0.77
       ],
       null,
       2380,
       0.39
      ],
      [
       "fly",
       "sao",
       [
        -9.86,
        1.31,
        -0.46
       ],
       [
        -9,
        1
       ],
       2
      ]
     ],
     "focus": null
    }
   ],
   "leave": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ]
   ]
  },
  {
   "zone": "b",
   "title": "Năm thói quen vàng",
   "light": "day",
   "travelMs": 5300,
   "camera": {
    "target": [
     -1.83,
     1.04,
     -0.53
    ],
    "dist": 6.08,
    "yaw": 6,
    "pitch": 6,
    "fov": 41
   },
   "close": {
    "target": [
     -1.83,
     1.04,
     -0.53
    ],
    "dist": 5.12,
    "yaw": 6,
    "pitch": 6,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": -2.97,
     "z": -0.12,
     "yaw": 48,
     "y": 0
    },
    "lichnho": {
     "x": -3.83,
     "z": -0.72,
     "yaw": 56,
     "y": 0
    },
    "sao": {
     "x": -1.71,
     "z": -0.76,
     "yaw": -24,
     "y": 1.22
    },
    "may": {
     "x": -0.19000000000000017,
     "z": 0.02,
     "yaw": -55,
     "y": 0
    },
    "nhim": {
     "x": 0.69,
     "z": -0.64,
     "yaw": -55,
     "y": 0
    },
    "bap": {
     "x": 1.5299999999999998,
     "z": 0.02,
     "yaw": -55,
     "y": 0
    }
   },
   "setup": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ],
    [
     "show",
     "event2"
    ]
   ],
   "cham": [
    {
     "goc": "t2.c1",
     "at": "com",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t2.c2",
     "at": "nhim",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t2.c3",
     "at": "bap",
     "d": [
      0,
      0.55,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t2.l1",
     "do": []
    },
    {
     "goc": "t2.l2",
     "do": [
      [
       "walk",
       "com",
       [
        -2.68,
        0.04
       ],
       [
        -0.92,
        1.8
       ],
       1.38,
       "pointAt"
      ],
      [
       "fly",
       "sao",
       [
        -1.2400000000000002,
        1.31,
        -0.76
       ],
       [
        -1.1500000000000001,
        2
       ],
       1.12
      ]
     ],
     "focus": {
      "target": [
       -1.6400000000000001,
       0.79,
       -0.53
      ],
      "dist": 3.68,
      "yaw": 6,
      "pitch": 21,
      "fov": 41
     },
     "interactive": {
      "type": "tap",
      "hint": "Đánh dấu ngày đầu tiên giữ lời hứa!",
      "doneText": "Việc nhỏ làm đều mỗi ngày sẽ thành thói quen.",
      "targets": [
       {
        "at": "event2",
        "size": 78
       }
      ],
      "seq": false,
      "onDone": [
       [
        "glow",
        "event2",
        0.37,
        550,
        0
       ],
       [
        "emit",
        "sparkle",
        [
         -1.29,
         0.38,
         -0.72
        ],
        {
         "n": 16,
         "area": [
          0.37,
          0.29,
          0.13
         ]
        }
       ],
       [
        "pose",
        "com",
        "cheer",
        [
         -1.85,
         2
        ],
        true
       ]
      ]
     }
    },
    {
     "goc": "t2.l3",
     "do": [
      [
       "fly",
       "sao",
       [
        -0.93,
        1.09,
        -0.67
       ],
       [
        -1.85,
        2
       ],
       1.34
      ]
     ]
    },
    {
     "goc": "t2.l4",
     "do": [
      [
       "walk",
       "lichnho",
       [
        -3.14,
        -0.41
       ],
       [
        -0.9900000000000001,
        1.8
       ],
       1.38,
       "pointAt"
      ],
      [
       "face",
       "com",
       [
        -1.23,
        -0.64
       ]
      ]
     ]
    },
    {
     "goc": "t2.l5",
     "do": [
      [
       "pose",
       "nhim",
       "wave",
       [
        -2.49,
        0.86
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -0.1481999999999999,
       0.72,
       -0.74
      ],
      "dist": 3.17,
      "yaw": 7,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t2.l6",
     "do": [
      [
       "pose",
       "bap",
       "wave",
       [
        -2.49,
        0.86
       ],
       true
      ]
     ],
     "focus": null
    }
   ],
   "leave": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ]
   ]
  },
  {
   "zone": "b",
   "title": "Tập thể dục trên cát",
   "light": "day",
   "travelMs": 2320,
   "camera": {
    "target": [
     1.87,
     1.04,
     -0.53
    ],
    "dist": 5.84,
    "yaw": -9,
    "pitch": 7,
    "fov": 41
   },
   "close": {
    "target": [
     1.87,
     1.04,
     -0.53
    ],
    "dist": 5.12,
    "yaw": -9,
    "pitch": 7,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": 1.1400000000000001,
     "z": 0.25,
     "yaw": 48,
     "y": 0
    },
    "lichnho": {
     "x": 0.14000000000000012,
     "z": -0.49,
     "yaw": 56,
     "y": 0
    },
    "sao": {
     "x": 1.3800000000000001,
     "z": -0.76,
     "yaw": -24,
     "y": 1.22
    },
    "may": {
     "x": 3.51,
     "z": 0.02,
     "yaw": -55,
     "y": 0
    },
    "nhim": {
     "x": 4.390000000000001,
     "z": -0.64,
     "yaw": -55,
     "y": 0
    },
    "bap": {
     "x": 5.23,
     "z": 0.02,
     "yaw": -55,
     "y": 0
    }
   },
   "setup": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ],
    [
     "show",
     "event3"
    ]
   ],
   "cham": [
    {
     "goc": "t3.c1",
     "at": "bap",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t3.c2",
     "at": "com",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t3.c3",
     "at": "sao",
     "d": [
      0,
      0.24,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t3.l1",
     "do": []
    },
    {
     "goc": "t3.l2",
     "do": [
      [
       "pose",
       "bap",
       "wave",
       [
        1.21,
        0.86
       ],
       true
      ],
      [
       "walk",
       "com",
       [
        1.4200000000000002,
        0.41
       ],
       [
        2.7800000000000002,
        1.8
       ],
       1.38,
       "pointAt"
      ],
      [
       "fly",
       "sao",
       [
        1.7200000000000002,
        1.31,
        -0.76
       ],
       [
        2.55,
        2
       ],
       1.12
      ],
      [
       "walk",
       "may",
       [
        3.22,
        0.21
       ],
       [
        1.52,
        1.8
       ],
       1.38,
       "pointAt"
      ],
      [
       "hop",
       "event3",
       [
        3.25,
        0.19,
        -0.6
       ],
       2,
       1080,
       null,
       0.84
      ],
      [
       "pose",
       "com",
       "cheer",
       [
        1.85,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       2.2,
       0.67,
       -0.53
      ],
      "dist": 3.25,
      "yaw": 19,
      "pitch": 15,
      "fov": 41
     }
    },
    {
     "goc": "t3.l3",
     "do": [
      [
       "fly",
       "sao",
       [
        2.77,
        1.09,
        -0.67
       ],
       [
        1.85,
        2
       ],
       1.34
      ]
     ]
    },
    {
     "goc": "t3.l4",
     "do": [
      [
       "pose",
       "com",
       "wave",
       [
        2.84,
        0.86
       ],
       true
      ],
      [
       "walk",
       "lichnho",
       [
        0.56,
        -0.41
       ],
       [
        2.71,
        1.8
       ],
       1.38,
       "pointAt"
      ],
      [
       "face",
       "com",
       [
        2.47,
        -0.64
       ]
      ],
      [
       "hop",
       "event3",
       [
        1.9600000000000002,
        0.2,
        -0.48
       ],
       2,
       1080,
       null,
       0.61
      ]
     ]
    },
    {
     "goc": "t3.l5",
     "do": [
      [
       "pose",
       "nhim",
       "wave",
       [
        1.21,
        0.86
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       3.5518000000000005,
       0.72,
       -0.74
      ],
      "dist": 3.17,
      "yaw": 7,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t3.l6",
     "do": [
      [
       "pose",
       "sao",
       "wave",
       [
        1.21,
        0.86
       ],
       true
      ]
     ],
     "focus": null
    }
   ],
   "leave": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ]
   ]
  },
  {
   "zone": "c",
   "title": "Lịch một ngày khoẻ",
   "light": "day",
   "travelMs": 5300,
   "camera": {
    "target": [
     12.02,
     1.04,
     -0.53
    ],
    "dist": 6.16,
    "yaw": 7,
    "pitch": 6,
    "fov": 41
   },
   "close": {
    "target": [
     12.02,
     1.04,
     -0.53
    ],
    "dist": 5.12,
    "yaw": 7,
    "pitch": 6,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": 10.620000000000001,
     "z": -0.28,
     "yaw": 48,
     "y": 0
    },
    "lichnho": {
     "x": 9.77,
     "z": 0.14,
     "yaw": 56,
     "y": 0
    },
    "sao": {
     "x": 13.14,
     "z": -0.76,
     "yaw": -24,
     "y": 1.22
    },
    "may": {
     "x": 13.66,
     "z": 0.02,
     "yaw": -55,
     "y": 0
    },
    "nhim": {
     "x": 14.54,
     "z": -0.64,
     "yaw": -55,
     "y": 0
    },
    "bap": {
     "x": 15.379999999999999,
     "z": 0.02,
     "yaw": -55,
     "y": 0
    }
   },
   "setup": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ],
    [
     "show",
     "event4"
    ]
   ],
   "cham": [
    {
     "goc": "t4.c1",
     "at": "may",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t4.c2",
     "at": "lichnho",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t4.c3",
     "at": "com",
     "d": [
      0,
      0.55,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t4.l1",
     "do": []
    },
    {
     "goc": "t4.l2",
     "do": [
      [
       "pose",
       "lichnho",
       "wave",
       [
        11.36,
        0.86
       ],
       true
      ],
      [
       "walk",
       "com",
       [
        11.39,
        0.04
       ],
       [
        12.93,
        1.8
       ],
       1.38,
       "pointAt"
      ],
      [
       "fly",
       "sao",
       [
        12.61,
        1.31,
        -0.76
       ],
       [
        12.7,
        2
       ],
       1.12
      ]
     ],
     "focus": {
      "target": [
       12.35,
       0.75,
       -0.53
      ],
      "dist": 3.61,
      "yaw": -9,
      "pitch": 13,
      "fov": 41
     }
    },
    {
     "goc": "t4.l3",
     "do": [
      [
       "pose",
       "com",
       "gasp",
       [
        12.99,
        0.86
       ],
       true
      ],
      [
       "fly",
       "sao",
       [
        12.92,
        1.09,
        -0.67
       ],
       [
        12,
        2
       ],
       1.34
      ],
      [
       "glow",
       "event4",
       0.37,
       550,
       0
      ],
      [
       "emit",
       "sparkle",
       [
        12.56,
        0.38,
        -0.72
       ],
       {
        "n": 16,
        "area": [
         0.37,
         0.29,
         0.13
        ]
       }
      ]
     ],
     "focus": {
      "target": [
       11.0754,
       0.72,
       -0.38
      ],
      "dist": 3.17,
      "yaw": -9,
      "pitch": 8,
      "fov": 41
     },
     "interactive": {
      "type": "pick",
      "hint": "Đến tối, mình xếp việc nào vào lịch?",
      "options": [
       "Đi ngủ sớm",
       "Thức chơi khuya"
      ],
      "answer": 0,
      "doneText": "Đi ngủ sớm!",
      "onDone": [
       [
        "pose",
        "com",
        "cheer",
        [
         12,
         2
        ],
        true
       ]
      ]
     }
    },
    {
     "goc": "t4.l4",
     "do": [
      [
       "walk",
       "lichnho",
       [
        10.71,
        -0.41
       ],
       [
        12.86,
        1.8
       ],
       1.38,
       "pointAt"
      ],
      [
       "face",
       "com",
       [
        12.62,
        -0.64
       ]
      ]
     ]
    },
    {
     "goc": "t4.l5",
     "do": [
      [
       "pose",
       "may",
       "wave",
       [
        11.36,
        0.86
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       13.1122,
       0.72,
       -0.08
      ],
      "dist": 3.17,
      "yaw": 7,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t4.l6",
     "do": [
      [
       "walk",
       "com",
       [
        12.34,
        0.43
       ],
       [
        13.83,
        1.8
       ],
       1.38,
       "pointAt"
      ]
     ],
     "focus": null
    }
   ],
   "leave": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ]
   ]
  },
  {
   "zone": "a",
   "title": "Ngôi nhà quý nhất",
   "light": "golden",
   "travelMs": 6000,
   "camera": {
    "target": [
     -11.99,
     1.07,
     -0.53
    ],
    "dist": 6.07,
    "yaw": -5,
    "pitch": 6,
    "fov": 41
   },
   "close": {
    "target": [
     -11.99,
     1.07,
     -0.53
    ],
    "dist": 5.12,
    "yaw": -5,
    "pitch": 6,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": -12.94,
     "z": 0.09,
     "yaw": 44,
     "y": 0
    },
    "lichnho": {
     "x": -13.82,
     "z": -0.52,
     "yaw": 49,
     "y": 0
    },
    "sao": {
     "x": -12.46,
     "z": -0.58,
     "yaw": 19,
     "y": 1.35
    },
    "minh": {
     "x": -10.96,
     "z": -0.08,
     "yaw": -45,
     "y": 0
    },
    "bap": {
     "x": -10.09,
     "z": -0.78,
     "yaw": -45,
     "y": 0
    }
   },
   "setup": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ],
    [
     "show",
     "event5"
    ],
    [
     "hold",
     "com",
     "event5",
     {
      "offset": [
       0,
       0.025,
       0.263
      ]
     }
    ]
   ],
   "cham": [
    {
     "goc": "t5.c1",
     "at": "com",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t5.c2",
     "at": "bap",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t5.c3",
     "at": "sao",
     "d": [
      0,
      0.24,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t5.l1",
     "do": [
      [
       "pose",
       "lichnho",
       "wave",
       [
        -12.64,
        0.86
       ],
       true
      ],
      [
       "show",
       "ship5"
      ],
      [
       "put",
       "ship5",
       [
        -13.52,
        0.31,
        -1.07
       ],
       null,
       1770,
       0.17
      ]
     ]
    },
    {
     "goc": "t5.l2",
     "do": [
      [
       "pose",
       "minh",
       "wave",
       [
        -12.64,
        0.86
       ],
       true
      ],
      [
       "face",
       "com",
       [
        -11,
        0
       ]
      ]
     ],
     "focus": {
      "target": [
       -11.92,
       0.71,
       -0.53
      ],
      "dist": 3.45,
      "yaw": 10,
      "pitch": 10,
      "fov": 41
     }
    },
    {
     "goc": "t5.l3",
     "do": [
      [
       "pose",
       "com",
       "wave",
       [
        -11.01,
        0.86
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -12.6298,
       0.72,
       -0.010000000000000009
      ],
      "dist": 3.17,
      "yaw": -9,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t5.l4",
     "do": [
      [
       "pose",
       "bap",
       "wave",
       [
        -12.64,
        0.86
       ],
       true
      ]
     ]
    },
    {
     "goc": "t5.l5",
     "do": [
      [
       "pose",
       "sao",
       "wave",
       [
        -12.64,
        0.86
       ],
       true
      ],
      [
       "glow",
       "event5",
       0.37,
       550,
       0
      ],
      [
       "emit",
       "sparkle",
       [
        -11.96,
        0.65,
        -0.63
       ],
       {
        "n": 16,
        "area": [
         0.37,
         0.29,
         0.13
        ]
       }
      ]
     ],
     "focus": {
      "target": [
       -12.308200000000001,
       1,
       -0.6799999999999999
      ],
      "dist": 3.17,
      "yaw": 7,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t5.l6",
     "do": [
      [
       "emit",
       "star",
       [
        -11.9,
        1.14,
        -0.63
       ],
       {
        "n": 22,
        "area": [
         1.3,
         0.36,
         0.2
        ]
       }
      ]
     ]
    },
    {
     "text": "Đến lượt bé phá án!",
     "do": [],
     "interactive": {
      "type": "quiz"
     }
    },
    {
     "goc": "ket",
     "do": [
      [
       "pose",
       "com",
       "cheer",
       [
        -12,
        2
       ],
       true
      ],
      [
       "pose",
       "lichnho",
       "wave",
       [
        -12,
        2
       ],
       true
      ],
      [
       "emit",
       "confetti",
       [
        -11.88,
        1.66,
        -0.63
       ],
       {
        "n": 27
       }
      ]
     ]
    }
   ],
   "leave": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ]
   ]
  }
 ],
 "sharedProps": [
  "lich",
  "tau",
  "bong",
  "sohon"
 ]
}
